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

    @TestVisible
    private static String search(String question, String brand) {
        if (String.isBlank(question)) {
            return '';
        }
        List<String> words = new List<String>();
        for (String w : question.toLowerCase().replaceAll('[^a-z0-9 ]', ' ').split(' ')) {
            if (w.length() > 3) {
                words.add(w);
            }
        }
        String brandKey = String.isBlank(brand) ? '' : brand.trim();
        List<Policy_FAQ__c> faqs = [
            SELECT Name, Question__c, Answer__c, Category__c, Brand__c
            FROM Policy_FAQ__c
            WHERE Brand__c = 'All' OR Brand__c = :brandKey
            WITH USER_MODE
            LIMIT 200
        ];
        List<ScoredFaq> scored = new List<ScoredFaq>();
        for (Policy_FAQ__c f : faqs) {
            String hay = (f.Name + ' ' + f.Question__c + ' ' + f.Answer__c + ' ' + f.Category__c).toLowerCase();
            Integer score = 0;
            for (String w : words) {
                if (hay.contains(w)) {
                    score++;
                }
            }
            if (score > 0) {
                scored.add(new ScoredFaq(f, score));
            }
        }
        scored.sort();
        List<String> parts = new List<String>();
        for (Integer i = 0; i < scored.size() && i < 2; i++) {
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
