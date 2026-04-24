from agents.nodes import intent_guard
from agents.state import AgentState
text = 'I need help regarding insurance pol'
state = AgentState({
    'messages': [type('M', (object,), {'content': text})],
    'intent_valid': True,
    'disease': '',
    'location': '',
    'hospitals': [],
    'current_hospital_idx': 0,
    'coverage_results': [],
    'best_hospital': {},
    'final_response': ''
})
out = intent_guard(state)
print('intent_valid=', out['intent_valid'])
print('final_response=' + out['final_response'])
