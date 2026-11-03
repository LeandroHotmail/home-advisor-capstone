/**
 * Home Advisor: catalog service layer.
 * Exposed to the agent through invocable actions and to external callers through CatalogApi (REST).
 * In the MVP, replace the SOQL below with a callout to the retailer's real catalog API (Named Credential).
 */
public with sharing class CatalogService {
    public static final Integer DEFAULT_ROWS = 6;
    private static final Integer PER_CATEGORY = 2;
    private static final Integer BUNDLE_PIECES = 4;

    public static List<Product2> search(String roomType, String style, Decimal budgetMax, String brand, Integer maxRows) {
        Integer lim = (maxRows == null || maxRows < 1 || maxRows > 20) ? DEFAULT_ROWS : maxRows;
        String roomLike = likeValue(roomType);
        String styleLike = likeValue(style);
        String brandLike = likeValue(brand);
        Decimal maxPrice = (budgetMax == null || budgetMax <= 0) ? 999999999 : budgetMax;
        List<Product2> candidates = [
            SELECT ProductCode, Name, Brand__c, Category__c, Style__c, Color__c, Price__c,
                   Width_cm__c, Depth_cm__c, Height_cm__c, Stock_Qty__c, Delivery_Days__c, Room_Types__c
            FROM Product2
            WHERE IsActive = true AND Stock_Qty__c > 0
              AND Room_Types__c LIKE :roomLike AND Style__c LIKE :styleLike
              AND Brand__c LIKE :brandLike AND Price__c <= :maxPrice
            WITH USER_MODE
            ORDER BY Category__c, Price__c
            LIMIT 60
        ];
        // Keep a small variety per category so the bundle can mix furniture types.
        Map<String, Integer> perCategory = new Map<String, Integer>();
        List<Product2> picked = new List<Product2>();
        for (Product2 p : candidates) {
            Integer n = perCategory.containsKey(p.Category__c) ? perCategory.get(p.Category__c) : 0;
            if (n < PER_CATEGORY && picked.size() < lim) {
                picked.add(p);
                perCategory.put(p.Category__c, n + 1);
            }
        }
        return picked;
    }

    public static String formatLine(Product2 p) {
        // Compact line for the bundle template; size, stock and delivery come from lookup_stock.
        return p.ProductCode + ' | ' + p.Name + ' | ' + p.Brand__c + ' | $' + String.valueOf(p.Price__c.setScale(0));
    }

    public static String searchSummary(String roomType, String style, Decimal budgetMax, String brand) {
        List<Product2> items = search(roomType, style, budgetMax, brand, DEFAULT_ROWS);
        if (items.isEmpty()) {
            return '';
        }
        List<String> lines = new List<String>();
        for (Product2 p : items) {
            lines.add(formatLine(p));
        }
        return String.join(lines, '\n');
    }

    // Room bundle picked in Apex, so the total always fits the budget: one piece per category, the most expensive
    // piece that still fits first (the sofa or bed anchors the room), up to BUNDLE_PIECES.
    public static String bundleSummary(String roomType, String style, Decimal budgetMax, String brand) {
        List<Product2> items = search(roomType, style, budgetMax, brand, 20);
        Boolean hasBudget = budgetMax != null && budgetMax > 0;
        Decimal cap = hasBudget ? budgetMax : 999999999;
        Decimal total = 0;
        Set<String> usedCategories = new Set<String>();
        List<String> lines = new List<String>();
        while (lines.size() < BUNDLE_PIECES) {
            Product2 best;
            for (Product2 p : items) {
                if (!usedCategories.contains(p.Category__c) && total + p.Price__c <= cap
                        && (best == null || p.Price__c > best.Price__c)) {
                    best = p;
                }
            }
            if (best == null) {
                break;
            }
            lines.add(formatLine(best));
            total += best.Price__c;
            usedCategories.add(best.Category__c);
        }
        if (lines.isEmpty()) {
            return '';
        }
        String head = 'Total: $' + String.valueOf(total.setScale(0))
            + (hasBudget ? ' of your $' + String.valueOf(budgetMax.setScale(0)) + ' budget' : '');
        return head + '\n' + String.join(lines, '\n');
    }

    public static String stockMessage(String productCode) {
        if (String.isBlank(productCode)) {
            return 'Please tell me the product code or name you want to check.';
        }
        String code = productCode.trim().toUpperCase();
        String nameLike = '%' + String.escapeSingleQuotes(productCode.trim()) + '%';
        List<Product2> found = [
            SELECT ProductCode, Name, Description, Brand__c, Category__c, Color__c, Price__c,
                   Width_cm__c, Depth_cm__c, Height_cm__c, Stock_Qty__c, Delivery_Days__c
            FROM Product2
            WHERE IsActive = true AND (ProductCode = :code OR Name LIKE :nameLike)
            WITH USER_MODE
            ORDER BY ProductCode
            LIMIT 1
        ];
        if (found.isEmpty()) {
            return 'I could not find a product matching "' + productCode.trim() + '".';
        }
        Product2 p = found[0];
        String head = p.ProductCode + ' ' + p.Name + details(p);
        if (p.Stock_Qty__c == null || p.Stock_Qty__c <= 0) {
            return head + ' It is currently out of stock. Estimated restock lead time is '
                + String.valueOf(p.Delivery_Days__c) + ' days.';
        }
        return head + ' It is in stock (' + String.valueOf(p.Stock_Qty__c)
            + ' units). Estimated delivery in ' + String.valueOf(p.Delivery_Days__c) + ' days.';
    }

    // Product details for the agent: brand, category, the one catalog color, price, size and description.
    @TestVisible
    private static String details(Product2 p) {
        List<String> parts = new List<String>();
        if (String.isNotBlank(p.Brand__c) || String.isNotBlank(p.Category__c)) {
            parts.add('(' + String.join(new List<String>{ nz(p.Brand__c), nz(p.Category__c) }, ', ').removeEnd(', ').removeStart(', ') + ').');
        }
        if (String.isNotBlank(p.Color__c)) {
            parts.add('Color: ' + p.Color__c + ' (the only color in the catalog).');
        }
        if (p.Price__c != null) {
            parts.add('Price: $' + String.valueOf(p.Price__c.setScale(0)) + '.');
        }
        if (p.Width_cm__c != null && p.Depth_cm__c != null && p.Height_cm__c != null) {
            parts.add('Size: ' + num(p.Width_cm__c) + ' x ' + num(p.Depth_cm__c) + ' x '
                + num(p.Height_cm__c) + ' cm (width x depth x height).');
        }
        if (String.isNotBlank(p.Description)) {
            parts.add(p.Description.trim().removeEnd('.') + '.');
        }
        return ' ' + String.join(parts, ' ');
    }

    private static String num(Decimal d) {
        return d.stripTrailingZeros().toPlainString();
    }

    private static String nz(String v) {
        return v == null ? '' : v;
    }

    private static String likeValue(String v) {
        return String.isBlank(v) ? '%' : '%' + String.escapeSingleQuotes(v.trim()) + '%';
    }
}
