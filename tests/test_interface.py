from streamlit.testing.v1 import AppTest
from pathlib import Path
from statespace.examples import EXEMPLOS

def test_full_interface_examples_and_capture():
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=40).run()
    assert not app.exception
    for name in EXEMPLOS:
        app.selectbox(key='example').select(name).run()
        app.button[0].click().run()
        app.button[1].click().run()
        assert not app.exception, (name,list(app.exception))
        assert not app.error, (name,[x.value for x in app.error])
        assert len(app.latex)>10
    app.checkbox(key='capture').check().run()
    assert not app.exception
    assert any(x.label=='← Voltar à edição' for x in app.button)
    next(x for x in app.button if x.label=='← Voltar à edição').click().run()
    assert not app.checkbox(key='capture').value

def test_task_checkboxes_update_selection_and_pole_fields():
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=40).run()
    app.checkbox(key='task_option_0').set_value(False).run()
    assert 'Estabilidade e polos' not in app.session_state['task']
    app.checkbox(key='task_option_6').set_value(True).run()
    assert 'Seguidor de degrau' in app.session_state['task']
    assert any(x.label=='Polos do seguidor (n + 1)' for x in app.text_input)
    assert not app.exception
