from src.rag import retrieve
MIN_SCORE=.08
def build_prompt(query,chunks,history=''):
    context='\n'.join(f"[{c['id']}] {c['text']}" for c in chunks)
    return f"Goal: Answer the customer question.\nContext: {context}\nHistory: {history}\nConstraint: Use only Context. If insufficient, refuse.\nFormat: concise answer with policy citation.\nExample: [P01] compensation is based on delay.\nQuestion: {query}"
def mock_llm(prompt):
    import re
    m=re.search(r'Context: (.*?)\nHistory:',prompt,re.S)
    context=m.group(1).strip() if m else ''
    if not context or context=='INSUFFICIENT':return 'No policy found for this question.'
    first=context.splitlines()[0]
    # Deterministic response uses the first retrieved section and cites it.
    return first[:700]
def answer(query):
    hits=retrieve(query,k=3)
    if not hits or hits[0]['score']<MIN_SCORE:return {'answer':'No policy found for this question.','sources':hits}
    return {'answer':mock_llm(build_prompt(query,hits)),'sources':hits}
