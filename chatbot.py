
import json 
with open ("faqs.json","r") as file:
    data=json.load(file)

def get_answer(user_question):
    user_question = user_question.lower()

    for faq in data[" faqs "]:
        if faq["question"].lower()==user_question:
            return faq["answers"]
        
    return " sorry,i dont have the answer "    