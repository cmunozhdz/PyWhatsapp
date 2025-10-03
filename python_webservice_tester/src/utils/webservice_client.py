class WebServiceClient:
    def __init__(self, wsdl_url):
        from zeep import Client
        self.client = Client(wsdl_url)

    def call_service(self, method_name, **kwargs):
        try:
            service_method = getattr(self.client.service, method_name)
            response = service_method(**kwargs)
            return response
        except Exception as e:
            return {"error": str(e)}

    @staticmethod
    def construct_request_data(data):
        # Implement any necessary logic to construct request data
        return data

    @staticmethod
    def handle_response(response):
        # Implement any necessary logic to handle the response
        return response