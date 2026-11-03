/**
 * Home Advisor V6b (latency twist T30): builds the room bundle in code instead of the LLM.
 * Picks up to 4 in-stock pieces from different categories, in a room-specific priority order,
 * and never goes over the budget. Returns the text the agent shows as is:
 *   Total: $1878 of your $2000 budget
 *   SOF-003 | Brixton Leather Sofa | $1599
 *   TBL-002 | Forge Coffee Table | $279
 * If fewer than 3 pieces fit it adds a "Budget note"; if nothing fits it lists the 2 lowest-priced matches;
 * empty only when nothing matches the room and style. Output name kept as productsSummary (same contract as search).
 */
public with sharing class BundleBuilderAction {
    public class Request {
        @InvocableVariable(label='Room Type' description='Living Room, Bedroom, Dining Room or Home Office' required=true)
        public String roomType;
        @InvocableVariable(label='Style' description='Preferred style' required=true)
        public String style;
        @InvocableVariable(label='Budget Max' description='Maximum total budget in USD' required=true)
        public Decimal budgetMax;
        @InvocableVariable(label='Brand' description='Optional brand filter')
        public String brand;
    }
    public class Response {
        @InvocableVariable(label='Products Summary' description='Ready-to-show bundle: a total line, then one line per piece; empty if nothing fits')
        public String productsSummary;
    }

    @InvocableMethod(label='Home Advisor: Build Room Bundle' description='Picks up to 4 in-stock pieces from different categories within the budget and returns the bundle text with the total')
    public static List<Response> run(List<Request> requests) {
        List<Response> out = new List<Response>();
        for (Request r : requests) {
            Response resp = new Response();
            resp.productsSummary = CatalogService.bundleSummary(r.roomType, r.style, r.budgetMax, r.brand);
            out.add(resp);
        }
        return out;
    }
}
