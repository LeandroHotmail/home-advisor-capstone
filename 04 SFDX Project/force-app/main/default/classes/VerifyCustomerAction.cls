public with sharing class VerifyCustomerAction {
    public class Request {
        @InvocableVariable(label='Order Number' description='Order number such as HA-100001' required=true)
        public String orderNumber;
        @InvocableVariable(label='Customer Email' description='Email address on the order' required=true)
        public String customerEmail;
    }
    public class Response {
        @InvocableVariable(label='Is Verified') public Boolean isVerified;
        @InvocableVariable(label='First Name') public String firstName;
        @InvocableVariable(label='Message') public String message;
    }

    public static Demo_Order__c findVerifiedOrder(String orderNumber, String email) {
        if (String.isBlank(orderNumber) || String.isBlank(email)) {
            return null;
        }
        String num = orderNumber.trim().toUpperCase();
        List<Demo_Order__c> orders = [
            SELECT Order_Number__c, Status__c, Carrier__c, Tracking_Number__c, Estimated_Delivery__c,
                   Items_Summary__c, Contact__r.FirstName, Contact__r.Email
            FROM Demo_Order__c
            WHERE Order_Number__c = :num
            WITH USER_MODE
            LIMIT 1
        ];
        if (orders.isEmpty() || orders[0].Contact__r == null || String.isBlank(orders[0].Contact__r.Email)) {
            return null;
        }
        return orders[0].Contact__r.Email.trim().toLowerCase() == email.trim().toLowerCase() ? orders[0] : null;
    }

    @InvocableMethod(label='Home Advisor: Verify Customer' description='Verifies that an order number and email address belong together')
    public static List<Response> run(List<Request> requests) {
        List<Response> out = new List<Response>();
        for (Request r : requests) {
            Response resp = new Response();
            Demo_Order__c o = findVerifiedOrder(r.orderNumber, r.customerEmail);
            if (o == null) {
                resp.isVerified = false;
                resp.firstName = '';
                resp.message = 'I could not match that order number and email. Please check both and try again.';
            } else {
                resp.isVerified = true;
                resp.firstName = o.Contact__r.FirstName;
                resp.message = 'Thanks, you are verified.';
            }
            out.add(resp);
        }
        return out;
    }
}
