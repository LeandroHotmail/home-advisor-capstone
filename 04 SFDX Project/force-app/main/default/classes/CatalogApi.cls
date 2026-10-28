/**
 * Mock "product catalog API" for the pilot.
 *   GET /services/apexrest/catalog/search?room=Living Room&style=Scandinavian&budget=2000&brand=Nordhaus
 *   GET /services/apexrest/catalog/stock/SOF-001
 */
@RestResource(urlMapping='/catalog/*')
global with sharing class CatalogApi {
    @HttpGet
    global static void doGet() {
        RestRequest req = RestContext.request;
        RestResponse res = RestContext.response;
        res.addHeader('Content-Type', 'application/json');
        String path = req.requestURI.substringAfter('/catalog/');
        if (path.startsWith('stock/')) {
            String code = EncodingUtil.urlDecode(path.substringAfter('stock/'), 'UTF-8');
            res.responseBody = Blob.valueOf(JSON.serialize(new Map<String, Object>{ 'message' => CatalogService.stockMessage(code) }));
            return;
        }
        Map<String, String> p = req.params;
        Decimal budget = String.isBlank(p.get('budget')) ? null : Decimal.valueOf(p.get('budget'));
        List<Product2> items = CatalogService.search(p.get('room'), p.get('style'), budget, p.get('brand'), 10);
        List<Map<String, Object>> out = new List<Map<String, Object>>();
        for (Product2 i : items) {
            out.add(new Map<String, Object>{
                'productCode' => i.ProductCode, 'name' => i.Name, 'brand' => i.Brand__c, 'category' => i.Category__c,
                'style' => i.Style__c, 'price' => i.Price__c, 'stockQty' => i.Stock_Qty__c, 'deliveryDays' => i.Delivery_Days__c
            });
        }
        res.responseBody = Blob.valueOf(JSON.serialize(out));
    }
}
