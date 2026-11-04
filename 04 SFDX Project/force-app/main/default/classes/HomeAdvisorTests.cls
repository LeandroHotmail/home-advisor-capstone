@IsTest
private class HomeAdvisorTests {
    @TestSetup
    static void setup() {
        Account a = new Account(Name = 'Test Household');
        insert a;
        Contact c = new Contact(FirstName = 'Alex', LastName = 'Tester', Email = 'alex.tester@example.com', AccountId = a.Id);
        insert c;
        List<Product2> ps = new List<Product2>{
            new Product2(Name = 'Test Sofa', ProductCode = 'TST-001', IsActive = true, Category__c = 'Sofa', Style__c = 'Scandinavian',
                Brand__c = 'Nordhaus', Room_Types__c = 'Living Room', Price__c = 800, Width_cm__c = 200, Depth_cm__c = 90, Height_cm__c = 80,
                Stock_Qty__c = 5, Delivery_Days__c = 7),
            new Product2(Name = 'Test Chair', ProductCode = 'TST-002', IsActive = true, Category__c = 'Armchair', Style__c = 'Scandinavian',
                Brand__c = 'Nordhaus', Room_Types__c = 'Living Room', Price__c = 300, Width_cm__c = 70, Depth_cm__c = 70, Height_cm__c = 80,
                Stock_Qty__c = 0, Delivery_Days__c = 20)
        };
        insert ps;
        insert new Demo_Order__c(Order_Number__c = 'HA-900001', Contact__c = c.Id, Status__c = 'In Transit', Carrier__c = 'TestCarrier',
            Tracking_Number__c = 'TRK1', Estimated_Delivery__c = Date.today().addDays(3), Items_Summary__c = 'Test Sofa');
        insert new Policy_FAQ__c(Name = 'Returns', Question__c = 'What is the return policy?', Answer__c = 'Returns are accepted within 30 days.',
            Category__c = 'Returns', Brand__c = 'All');
        insert new List<Policy_FAQ__c>{
            new Policy_FAQ__c(Name = 'Care oak', Question__c = 'How do I care for oak and pine furniture?', Answer__c = 'Wipe with a soft damp cloth.',
                Category__c = 'Care', Brand__c = 'Nordhaus'),
            new Policy_FAQ__c(Name = 'Payment', Question__c = 'How can I pay?', Answer__c = 'Payment is handled at secure checkout.',
                Category__c = 'Payment', Brand__c = 'All')
        };
    }

    @IsTest
    static void searchReturnsOnlyInStockMatches() {
        CatalogSearchAction.Request r = new CatalogSearchAction.Request();
        r.roomType = 'Living Room';
        r.style = 'Scandinavian';
        r.budgetMax = 2000;
        List<CatalogSearchAction.Response> res = CatalogSearchAction.run(new List<CatalogSearchAction.Request>{ r });
        System.assert(res[0].productsSummary.contains('TST-001'));
        System.assert(!res[0].productsSummary.contains('TST-002'));
    }

    @IsTest
    static void searchWithTinyBudgetReturnsEmpty() {
        System.assertEquals('', CatalogService.searchSummary('Living Room', 'Scandinavian', 50, null));
    }

    @IsTest
    static void searchSummaryIsCompactAndCapped() {
        List<Product2> ps = new List<Product2>();
        for (Integer i = 0; i < 8; i++) {
            ps.add(new Product2(Name = 'Cap Item ' + i, ProductCode = 'CAP-00' + i, IsActive = true, Category__c = 'Zone ' + Math.mod(i, 4),
                Style__c = 'Scandinavian', Brand__c = 'Nordhaus', Room_Types__c = 'Living Room', Price__c = 100 + i,
                Width_cm__c = 50, Depth_cm__c = 50, Height_cm__c = 50, Stock_Qty__c = 2, Delivery_Days__c = 5));
        }
        insert ps;
        String s = CatalogService.searchSummary('Living Room', 'Scandinavian', 2000, null);
        System.assertEquals(CatalogService.DEFAULT_ROWS, s.split('\n').size(), s);
        System.assert(s.contains('TST-001 | Test Sofa | Nordhaus | $800'), s);
        System.assert(!s.contains(' cm') && !s.contains('stock') && !s.contains('delivery'), s);
    }

    @IsTest
    static void bundleFitsBudgetWithOnePiecePerCategory() {
        List<Product2> ps = new List<Product2>();
        List<String> categories = new List<String>{ 'Sofa', 'Rug', 'Coffee Table', 'Lighting', 'Bookshelf' };
        List<Integer> prices = new List<Integer>{ 600, 400, 250, 150, 100 };
        for (Integer i = 0; i < categories.size(); i++) {
            ps.add(new Product2(Name = 'Bundle Item ' + i, ProductCode = 'BND-00' + i, IsActive = true, Category__c = categories[i],
                Style__c = 'Scandinavian', Brand__c = 'Nordhaus', Room_Types__c = 'Living Room', Price__c = prices[i],
                Stock_Qty__c = 2, Delivery_Days__c = 5));
        }
        insert ps;
        String tight = CatalogService.bundleSummary('Living Room', 'Scandinavian', 1250, null);
        System.assert(tight.startsWith('Total: $1200 of your $1250 budget'), tight);
        System.assert(tight.contains('TST-001') && tight.contains('BND-001') && !tight.contains('BND-000'), tight);
        String wide = CatalogService.bundleSummary('Living Room', 'Scandinavian', 5000, null);
        System.assertEquals(5, wide.split('\n').size(), wide);
        System.assert(wide.startsWith('Total: $1600 of your $5000 budget') && !wide.contains('BND-004'), wide);
        System.assertEquals('', CatalogService.bundleSummary('Living Room', 'Scandinavian', 50, null));

        CatalogSearchAction.Request r = new CatalogSearchAction.Request();
        r.roomType = 'Living Room';
        r.style = 'Scandinavian';
        r.budgetMax = 1250;
        System.assertEquals(tight, CatalogSearchAction.run(new List<CatalogSearchAction.Request>{ r })[0].bundleSummary);
    }

    @IsTest
    static void stockMessages() {
        System.assert(CatalogService.stockMessage('TST-001').contains('in stock'));
        System.assert(CatalogService.stockMessage('TST-002').contains('out of stock'));
        System.assert(CatalogService.stockMessage('ZZZ-999').contains('could not find'));
        System.assert(CatalogService.stockMessage('').contains('Please tell me'));
        StockDeliveryAction.Request s = new StockDeliveryAction.Request();
        s.productCode = 'TST-001';
        System.assert(StockDeliveryAction.run(new List<StockDeliveryAction.Request>{ s })[0].deliveryMessage.contains('in stock'));
    }

    @IsTest
    static void verificationAndOrderStatus() {
        VerifyCustomerAction.Request v = new VerifyCustomerAction.Request();
        v.orderNumber = 'ha-900001';
        v.customerEmail = 'ALEX.TESTER@example.com';
        System.assertEquals(true, VerifyCustomerAction.run(new List<VerifyCustomerAction.Request>{ v })[0].isVerified);
        v.customerEmail = 'someone.else@example.com';
        System.assertEquals(false, VerifyCustomerAction.run(new List<VerifyCustomerAction.Request>{ v })[0].isVerified);

        OrderStatusAction.Request o = new OrderStatusAction.Request();
        o.orderNumber = 'HA-900001';
        o.customerEmail = 'alex.tester@example.com';
        System.assert(OrderStatusAction.run(new List<OrderStatusAction.Request>{ o })[0].statusMessage.contains('In Transit'));
        o.customerEmail = 'wrong@example.com';
        System.assert(OrderStatusAction.run(new List<OrderStatusAction.Request>{ o })[0].statusMessage.contains('cannot share'));
    }

    @IsTest
    static void faqSearch() {
        FaqSearchAction.Request r = new FaqSearchAction.Request();
        r.question = 'What is your return policy?';
        System.assert(FaqSearchAction.run(new List<FaqSearchAction.Request>{ r })[0].answer.contains('30 days'));
    }

    @IsTest
    static void restApi() {
        RestRequest req = new RestRequest();
        req.requestURI = '/services/apexrest/catalog/stock/TST-001';
        req.httpMethod = 'GET';
        RestContext.request = req;
        RestContext.response = new RestResponse();
        CatalogApi.doGet();
        System.assert(RestContext.response.responseBody.toString().contains('in stock'));

        RestRequest req2 = new RestRequest();
        req2.requestURI = '/services/apexrest/catalog/search';
        req2.httpMethod = 'GET';
        req2.addParameter('room', 'Living Room');
        req2.addParameter('style', 'Scandinavian');
        req2.addParameter('budget', '2000');
        RestContext.request = req2;
        RestContext.response = new RestResponse();
        CatalogApi.doGet();
        System.assert(RestContext.response.responseBody.toString().contains('TST-001'));
    }

    @IsTest
    static void faqFindsBrandSpecificCareWithoutBrand() {
        FaqSearchAction.Request r = new FaqSearchAction.Request();
        r.question = 'How should I clean oak furniture?';
        System.assert(FaqSearchAction.run(new List<FaqSearchAction.Request>{ r })[0].answer.contains('damp cloth'));
    }

    @IsTest
    static void faqMatchesShortKeywords() {
        FaqSearchAction.Request r = new FaqSearchAction.Request();
        r.question = 'How can I pay?';
        System.assert(FaqSearchAction.run(new List<FaqSearchAction.Request>{ r })[0].answer.contains('secure checkout'));
    }

    @IsTest
    static void stockMessageIncludesProductDetails() {
        String m = CatalogService.stockMessage('Test Sofa');
        System.assert(m.contains('200 x 90 x 80 cm'), m);
        System.assert(m.contains('$800'), m);
        System.assert(m.contains('in stock'), m);
    }

    @IsTest
    static void deliveredOrderShowsDateAndTracking() {
        Demo_Order__c o = [SELECT Order_Number__c, Status__c, Carrier__c, Tracking_Number__c, Estimated_Delivery__c, Items_Summary__c
                           FROM Demo_Order__c WHERE Order_Number__c = 'HA-900001' LIMIT 1];
        o.Status__c = 'Delivered';
        String m = OrderStatusAction.describe(o);
        System.assert(m.contains('Delivered on'), m);
        System.assert(m.contains('TRK1'), m);
    }

    @IsTest
    static void faqUsesProductMaterialAndEverydayWords() {
        insert new Product2(Name = 'Sola Test Bed', ProductCode = 'TST-003', IsActive = true, Category__c = 'Bed', Style__c = 'Scandinavian',
            Brand__c = 'Nordhaus', Room_Types__c = 'Bedroom', Color__c = 'Natural Pine', Price__c = 500, Width_cm__c = 160, Depth_cm__c = 200,
            Height_cm__c = 90, Stock_Qty__c = 3, Delivery_Days__c = 7);
        FaqSearchAction.Request r = new FaqSearchAction.Request();
        r.question = 'How do I take care of the Sola bed?';
        System.assert(FaqSearchAction.run(new List<FaqSearchAction.Request>{ r })[0].answer.contains('damp cloth'));
        r.question = 'If the sofa does not fit, can I send it back?';
        System.assert(FaqSearchAction.run(new List<FaqSearchAction.Request>{ r })[0].answer.contains('30 days'));
    }
}
