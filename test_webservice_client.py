import pytest
from python-webservice-tester/src/utils.webservice_client import WebServiceClient

@pytest.fixture
def ws_client():
    # Usa un WSDL de prueba o un mock si es posible
    wsdl_url = "https://cdd.polakgrupo.com/Kioscodev/aws_importarcolaboradorxid.aspx?wsdl"
    return WebServiceClient(wsdl_url)

def test_call_service_error(ws_client):
    # Llama a un método inexistente para forzar un error controlado
    response = ws_client.call_service('MetodoInexistente')
    assert 'error' in response

def test_construct_request_data():
    data = {'foo': 'bar'}
    result = WebServiceClient.construct_request_data(data)
    assert result == data

def test_handle_response():
    response = {'status': 'ok'}
    result = WebServiceClient.handle_response(response)
    assert result == response
