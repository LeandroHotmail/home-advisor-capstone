public with sharing class FaqSearchAction {
    public class Request {
        @InvocableVariable(label='Question' description='The shopper question about delivery, returns, assembly, care, warranty or showrooms' required=true)
        public String question;
        @InvocableVariable(label='Brand' description='Optional brand')
        public String brand;
    }
    public class Response {
        @InvocableVariable(label='Answer' description='Best matching FAQ answers, empty if none')
        public String answer;
    }
    @InvocableMethod(label='Home Advisor: Search FAQ' description='Finds the best matching policy or FAQ answers')
    public static List<Response> run(List<Request> requests) {
        List<Response> out = new List<Response>();
        for (Request r : requests) {
            Response resp = new Response();
            resp.answer = search(r.question, r.brand);
            out.add(resp);
        }
        return out;
    }

    // Words that appear in almost every question and add no meaning to the match.
    private static final Set<String> STOP = new Set<String>{
        'the', 'and', 'for', 'you', 'your', 'can', 'how', 'what', 'does', 'are', 'with', 'this', 'that', 'have', 'from',
        'will', 'would', 'should', 'about', 'any', 'get', 'see', 'our', 'need', 'furniture', 'item', 'items', 'there', 'when', 'where'
    };

    private static final Map<String, String> SYN = new Map<String, String>{
        'back' => 'return', 'reschedule' => 'change', 'move' => 'change'
    };

    @TestVisible
    private static String search(String question, String brand) {
        if (String.isBlank(question)) {
            return '';
        }
        List<String> words = new List<String>();
        for (String w : question.toLowerCase().replaceAll('[^a-z0-9 ]', ' ').split(' ')) {
            if (w.length() >= 3 && !STOP.contains(w)) {
                words.add(w);
            }
        }
        // Everyday words for policy terms (send it back = return, move a delivery = change it).
        for (String w : new List<String>(words)) {
            if (SYN.containsKey(w) && !words.contains(SYN.get(w))) {
                words.add(SYN.get(w));
            }
        }
        // A product named in the question adds its material and color: care FAQs are by material (pine, walnut, leather).
        for (Product2 p : [SELECT Name, Color__c, Description FROM Product2 WHERE IsActive = true WITH USER_MODE LIMIT 200]) {
            String first = p.Name.split(' ')[0].toLowerCase();
            if (first.length() >= 4 && words.contains(first)) {
                String extra = ((p.Color__c == null ? '' : p.Color__c) + ' ' + (p.Description == null ? '' : p.Description)).toLowerCase();
                for (String w : extra.replaceAll('[^a-z0-9 ]', ' ').split(' ')) {
                    if (w.length() >= 3 && !STOP.contains(w) && !words.contains(w)) {
                        words.add(w);
                    }
                }
            }
        }
        if (words.isEmpty()) {
            return '';
        }
        String brandKey = String.isBlank(brand) ? '' : brand.trim();
        // No brand given: search every FAQ (care answers are brand-specific). Brand given: that brand plus the shared ones.
        List<Policy_FAQ__c> faqs = String.isBlank(brandKey)
            ? [SELECT Name, Question__c, Answer__c, Category__c, Brand__c FROM Policy_FAQ__c WITH USER_MODE LIMIT 200]
            : [SELECT Name, Question__c, Answer__c, Category__c, Brand__c FROM Policy_FAQ__c
               WHERE Brand__c = 'All' OR Brand__c = :brandKey WITH USER_MODE LIMIT 200];
        List<ScoredFaq> scored = new List<ScoredFaq>();
        for (Policy_FAQ__c f : faqs) {
            String q = (f.Question__c + ' ' + f.Category__c).toLowerCase();
            String hay = (f.Name + ' ' + f.Answer__c).toLowerCase();
            Integer score = 0;
            for (String w : words) {
                // a 5-letter stem also matches word forms (clean / cleaning, deliver / delivery)
                String stem = w.length() > 5 ? w.substring(0, 5) : w;
                if (q.contains(stem)) {
                    score += 2;
                } else if (hay.contains(stem)) {
                    score += 1;
                }
            }
            if (score > 0) {
                scored.add(new ScoredFaq(f, score));
            }
        }
        scored.sort();
        List<String> parts = new List<String>();
        for (Integer i = 0; i < scored.size() && i < 3; i++) {
            parts.add(scored[i].faq.Question__c + ' ' + scored[i].faq.Answer__c);
        }
        return String.join(parts, '\n');
    }

    private class ScoredFaq implements Comparable {
        Policy_FAQ__c faq;
        Integer score;
        ScoredFaq(Policy_FAQ__c f, Integer s) {
            faq = f;
            score = s;
        }
        public Integer compareTo(Object other) {
            ScoredFaq o = (ScoredFaq) other;
            return o.score - score; // highest score first
        }
    }
}
