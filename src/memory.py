from collections import deque
MAX_CONTEXT_TOKENS=150
class Memory:
    def __init__(self):self.buffer=[];self.key_facts={};self.vector_turns=[]
    def add(self,user,assistant):
        self.buffer.extend([{'role':'user','content':user},{'role':'assistant','content':assistant}]);n=len(self.vector_turns)+1;self.vector_turns.append({'turn':n,'text':user})
        import re
        m=re.search(r"(?:i am|my name is) ([A-Za-z]+)",user,re.I)
        if m:self.key_facts['name']=m.group(1)
        m=re.search(r'from ([A-Za-z ]+)',user,re.I)
        if m:self.key_facts['city']=m.group(1).strip()
        m=re.search(r'ORD\d{6}',user,re.I)
        if m:self.key_facts['last_order_id']=m.group(0).upper()
    def history_for_prompt(self,max_tokens=MAX_CONTEXT_TOKENS):
        kept=[];count=0
        for turn in reversed(self.buffer):
            n=len(turn['content'].split())
            if count+n>max_tokens:break
            kept.append(turn);count+=n
        return list(reversed(kept)),count,len(self.buffer)-len(kept)
    def recall(self,query,k=2):
        if not self.vector_turns:return []
        from sklearn.feature_extraction.text import TfidfVectorizer
        docs=[x['text'] for x in self.vector_turns]+[query];m=TfidfVectorizer().fit_transform(docs);s=(m[-1]@m[:-1].T).toarray()[0];ix=s.argsort()[::-1][:k]
        return [{'turn':self.vector_turns[i]['turn'],'text':self.vector_turns[i]['text'],'score':float(s[i])} for i in ix if s[i]>0]
