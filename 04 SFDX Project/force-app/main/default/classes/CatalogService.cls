/**
 * Home Advisor: catalog service layer.
 * Exposed to the agent through invocable actions and to external callers through CatalogApi (REST).
 * In the MVP, replace the SOQL below with a callout to the retailer's real catalog API (Named Credential).
 */
public with sharing class CatalogService {
    public static final Integer DEFAULT_ROWS = 10;
    private static final Integer PER_CATEGORY = 2;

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
        return p.ProductCode + ' | ' + p.Name + ' | ' + p.Brand__c + ' | $' + String.valueOf(p.Price__c.setScale(0))
            + ' | ' + String.valueOf(p.Width_cm__c) + 'x' + String.valueOf(p.Depth_cm__c) + 'x' + String.valueOf(p.Height_cm__c) + ' cm'
            + ' | stock ' + String.valueOf(p.Stock_Qty__c) + ' | delivery ' + String.valueOf(p.Delivery_Days__c) + ' days';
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

    // ---- V6b (latency twist T30): the room bundle is picked in code, so it is always within budget ----
    public static final Integer BUNDLE_MAX_PIECES = 4;
    // Main piece of each room first, then the pieces that complete it.
    private static final List<String> BUNDLE_ORDER = new List<String>{
        'Sofa', 'Bed', 'Dining Table', 'Desk', 'Office Chair', 'Dining Chair', 'Coffee Table', 'Armchair',
        'Nightstand', 'Dresser', 'TV Unit', 'Sideboard', 'Bookshelf', 'Rug', 'Lighting'
    };

    // Up to 4 in-stock pieces from different categories; the lowest-priced matching piece per category
    // that still fits the remaining budget. Same input always gives the same bundle.
    public static List<Product2> pickBundle(String roomType, String style, Decimal budgetMax, String brand) {
        List<Product2> picked = new List<Product2>();
        if (budgetMax == null || budgetMax <= 0) {
            return picked;
        }
        Map<String, List<Product2>> byCategory = new Map<String, List<Product2>>();
        for (Product2 p : search(roomType, style, budgetMax, brand, 20)) {
            if (p.Price__c == null) {
                continue;
            }
            String cat = String.isBlank(p.Category__c) ? 'Other' : p.Category__c;
            if (!byCategory.containsKey(cat)) {
                byCategory.put(cat, new List<Product2>());
            }
            byCategory.get(cat).add(p); // search() returns each category sorted by price
        }
        List<String> order = new List<String>();
        for (String c : BUNDLE_ORDER) {
            if (byCategory.containsKey(c)) {
                order.add(c);
            }
        }
        List<String> others = new List<String>(byCategory.keySet());
        others.sort();
        for (String c : others) {
            if (!order.contains(c)) {
                order.add(c);
            }
        }
        Decimal total = 0;
        for (String c : order) {
            if (picked.size() >= BUNDLE_MAX_PIECES) {
                break;
            }
            for (Product2 p : byCategory.get(c)) {
                if (total + p.Price__c <= budgetMax) {
                    picked.add(p);
                    total += p.Price__c;
                    break;
                }
            }
        }
        return picked;
    }

    // Ready-to-show text for the agent. Empty only when nothing matches the room and style at all.
    public static String bundleSummary(String roomType, String style, Decimal budgetMax, String brand) {
        String prefix = '';
        String usedBrand = brand;
        List<Product2> picked = pickBundle(roomType, style, budgetMax, brand);
        if (picked.isEmpty() && String.isNotBlank(brand)) {
            List<Product2> anyBrand = pickBundle(roomType, style, budgetMax, null);
            if (!anyBrand.isEmpty()) {
                prefix = 'No ' + brand.trim() + ' pieces match this request. Best options from the other brands:\n';
                picked = anyBrand;
                usedBrand = null;
            }
        }
        if (picked.isEmpty()) {
            return budgetTooLow(roomType, style, budgetMax, brand);
        }
        Decimal total = 0;
        List<String> lines = new List<String>();
        for (Product2 p : picked) {
            total += p.Price__c;
            lines.add(bundleLine(p));
        }
        String head = prefix + 'Total: $' + money(total) + ' of your $' + money(budgetMax) + ' budget';
        String text = head + '\n' + String.join(lines, '\n');
        // Note only when the budget (not the catalog) left matching categories out.
        if (picked.size() < 3 && picked.size() < matchingCategories(roomType, style, usedBrand)) {
            text += '\nBudget note: only ' + picked.size() + (picked.size() == 1 ? ' piece fits' : ' pieces fit')
                + ' this budget. A higher budget would add more pieces.';
        }
        return text;
    }

    private static Integer matchingCategories(String roomType, String style, String brand) {
        Set<String> cats = new Set<String>();
        for (Product2 p : search(roomType, style, null, brand, 20)) {
            cats.add(String.isBlank(p.Category__c) ? 'Other' : p.Category__c);
        }
        return cats.size();
    }

    // Matching pieces exist but none fits the budget: show the two lowest-priced ones. Empty if nothing matches.
    private static String budgetTooLow(String roomType, String style, Decimal budgetMax, String brand) {
        List<Product2> all = search(roomType, style, null, brand, 20);
        if (all.isEmpty() || budgetMax == null || budgetMax <= 0) {
            return '';
        }
        List<Product2> cheapest = new List<Product2>();
        for (Integer k = 0; k < 2 && !all.isEmpty(); k++) {
            Integer best = 0;
            for (Integer i = 1; i < all.size(); i++) {
                if (all[i].Price__c < all[best].Price__c) {
                    best = i;
                }
            }
            cheapest.add(all.remove(best));
        }
        List<String> lines = new List<String>();
        for (Product2 p : cheapest) {
            lines.add(bundleLine(p));
        }
        return 'No matching piece fits the $' + money(budgetMax) + ' budget. The lowest-priced matching pieces are:\n'
            + String.join(lines, '\n');
    }

    private static String bundleLine(Product2 p) {
        return p.ProductCode + ' | ' + p.Name + ' | ' + nz(p.Brand__c) + ' | $' + money(p.Price__c);
    }

    private static String money(Decimal d) {
        return String.valueOf(d.setScale(0));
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
