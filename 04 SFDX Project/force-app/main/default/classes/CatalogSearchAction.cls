public with sharing class CatalogSearchAction {
    public class Request {
        @InvocableVariable(label='Room Type' description='Living Room, Bedroom, Dining Room or Home Office' required=true)
        public String roomType;
        @InvocableVariable(label='Style' description='Scandinavian, Modern, Industrial, Traditional or Mid-century' required=true)
        public String style;
        @InvocableVariable(label='Budget Max' description='Maximum total budget in USD' required=true)
        public Decimal budgetMax;
        @InvocableVariable(label='Brand' description='Optional brand filter')
        public String brand;
    }
    public class Response {
        @InvocableVariable(label='Products Summary' description='One line per matching in-stock product')
        public String productsSummary;
        @InvocableVariable(label='Bundle Summary' description='Room bundle within budget: a total line, then one line per piece')
        public String bundleSummary;
    }
    @InvocableMethod(label='Home Advisor: Search Catalog' description='Finds in-stock catalog products that match room type, style, budget and optional brand')
    public static List<Response> run(List<Request> requests) {
        List<Response> out = new List<Response>();
        for (Request r : requests) {
            Response resp = new Response();
            resp.productsSummary = CatalogService.searchSummary(r.roomType, r.style, r.budgetMax, r.brand);
            resp.bundleSummary = CatalogService.bundleSummary(r.roomType, r.style, r.budgetMax, r.brand);
            out.add(resp);
        }
        return out;
    }
}
