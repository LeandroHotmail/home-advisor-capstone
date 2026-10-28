public with sharing class StockDeliveryAction {
    public class Request {
        @InvocableVariable(label='Product Code' description='Product code such as SOF-001, or part of the product name' required=true)
        public String productCode;
    }
    public class Response {
        @InvocableVariable(label='Delivery Message' description='Plain-language stock and delivery message')
        public String deliveryMessage;
    }
    @InvocableMethod(label='Home Advisor: Check Stock and Delivery' description='Returns stock status and delivery estimate for a product')
    public static List<Response> run(List<Request> requests) {
        List<Response> out = new List<Response>();
        for (Request r : requests) {
            Response resp = new Response();
            resp.deliveryMessage = CatalogService.stockMessage(r.productCode);
            out.add(resp);
        }
        return out;
    }
}
