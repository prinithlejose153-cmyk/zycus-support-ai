import sys, json
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.task1_triage import triage_ticket, retrieve_kb_doc
from src.task2_tam_summary import summarize_account

def test_official_dataset_contract():
    root=Path(__file__).resolve().parent.parent
    tickets=json.loads((root/'data/tickets.json').read_text()); accounts=json.loads((root/'data/accounts.json').read_text())
    assert len(tickets)==500 and len(accounts)==50
    assert len(list((root/'knowledge-base').rglob('*.md')))==9

def test_triage_returns_required_fields():
    r=triage_ticket({'ticket_id':'TKT-10054','subject':'Key rotation question','body':'How do I rotate a key in SecureVault?','product':'SecureVault'})
    assert {'ticket_id','product_area','issue_category','urgency','urgency_reason','matched_kb_doc','kb_match_score','recommended_team','churn_risk_flagged','draft_response','prompt_version','llm_backend'} <= r.keys()
    assert r['urgency'] in {'P1','P2','P3','P4'}

def test_triage_rejects_empty_ticket():
    with pytest.raises(ValueError): triage_ticket({'subject':'','body':''})

def test_kb_retrieval_reads_nested_official_corpus():
    doc,score=retrieve_kb_doc('SecureVault SAML assertion expired group mapping authentication')
    assert doc is not None and doc.endswith('.md') and score>0

def test_account_brief_has_required_sections():
    b=summarize_account('ACC-3336')
    assert b['executive_summary'] and b['open_risks'] and b['recommended_talking_points']
    assert isinstance(b['flagged_tickets'],list)

def test_account_brief_deterministic():
    assert summarize_account('ACC-3336')==summarize_account('ACC-3336')

def test_unknown_account_raises():
    with pytest.raises(ValueError): summarize_account('ACC-DOES-NOT-EXIST')

def test_task1_llm_path_schema(monkeypatch):
    from src import llm_client, task1_triage
    class FakeLLM:
        backend_name='fake-llm'
        def complete(self,**kwargs):
            return llm_client.LLMResponse(text=json.dumps({'product_area':'Key Management','issue_category':'How-To','urgency':'P3','urgency_reason':'Customer asks for guidance.','recommended_team':'Security & Identity Support (Tier 2)','churn_risk_flagged':False,'draft_response':'Thanks; we will share the relevant guidance.'}),model='fake',prompt_version=kwargs['prompt_version'],backend='fake-llm')
    monkeypatch.setattr(task1_triage,'get_llm',lambda:FakeLLM())
    r=triage_ticket({'ticket_id':'X','subject':'How to rotate keys','body':'Please explain key rotation in SecureVault.','product':'SecureVault'})
    assert r['llm_backend']=='fake-llm' and r['urgency']=='P3'

def test_task2_llm_path_quote_guard(monkeypatch):
    from src import llm_client, task2_tam_summary
    class FakeLLM:
        backend_name='fake-llm'
        def complete(self,**kwargs):
            return llm_client.LLMResponse(text=json.dumps({'executive_summary':'Account health is being reviewed. Usage signals are monitored. Recent support activity is limited. The TAM should confirm priorities.','open_risks':['Review account health signals.'],'flagged_tickets':[{'ticket_id':'FAKE','reason':'fabricated','quote':'not real'}],'recommended_talking_points':['Confirm roadmap alignment.']}),model='fake',prompt_version=kwargs['prompt_version'],backend='fake-llm')
    monkeypatch.setattr(task2_tam_summary,'get_llm',lambda:FakeLLM())
    r=task2_tam_summary.summarize_account('ACC-3336')
    assert r['llm_backend']=='fake-llm' and all(x['ticket_id']!='FAKE' for x in r['flagged_tickets'])
