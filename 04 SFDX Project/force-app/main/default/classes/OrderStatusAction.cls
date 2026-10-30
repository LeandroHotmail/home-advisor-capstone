public with sharing class OrderStatusAction {
    public class Request {
        @InvocableVariable(label='Order Number' required=true)
        public String orderNumber;
        @InvocableVariable(label='Customer Email' required=true)
        public String customerEmail;
    }
    public class Response {
        @InvocableVariable(label='Status Message' description='Plain-language order status')
        public String statusMessage;
    }
    @InvocableMethod(label='Home Advisor: Get Order Status' description='Returns the status of an order after re-checking the order number and email')
    public static List<Response> run(List<Request> requests) {
        List<Response> out = new List<Response>();
        for (Request r : requests) {
            Response resp = new Response();
            // Re-verify inside the action so the agent can never skip identity verification.
            Demo_Order__c o = VerifyCustomerAction.findVerifiedOrder(r.orderNumber, r.customerEmail);
            if (o == null) {
                resp.statusMessage = 'I cannot share order details until the order number and email are verified.';
            } else {
                resp.statusMessage = describe(o);
            }
            out.add(resp);
        }
        return out;
    }

    @TestVisible
    private static String describe(Demo_Order__c o) {
        String eta = o.Estimated_Delivery__c == null ? 'to be confirmed' : o.Estimated_Delivery__c.format();
        String track = String.isBlank(o.Tracking_Number__c) ? '' : ' Carrier: ' + o.Carrier__c + ', tracking ' + o.Tracking_Number__c + '.';
        String items = String.isBlank(o.Items_Summary__c) ? '' : ' Items: ' + o.Items_Summary__c + '.';
        String s = 'Order ' + o.Order_Number__c + ' is ' + o.Status__c + '.';
        if (o.Status__c == 'Delivered') {
            String delivered = o.Estimated_Delivery__c == null ? '' : ' Delivered on ' + eta + '.';
            return s + delivered + track + items;
        }
        if (o.Status__c == 'Cancelled') {
            return s + items + ' For refund questions I can connect you with a team member.';
        }
        if (o.Status__c == 'Delayed') {
            return s + ' New estimated delivery: ' + eta + '.' + track + items + ' I am sorry for the delay; I can connect you with a team member if you want to discuss options.';
        }
        return s + ' Estimated delivery: ' + eta + '.' + track + items;
    }
}
