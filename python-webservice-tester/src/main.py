

def main():
    # Initialize the web service client
    from zeep import Client
    wsdl = "https://cmhsoluciones.com/KbOrgKbtest2/aws_importarcolaboradorxid.aspx?wsdl"
    client = Client(wsdl)

    # Example of calling a method from the web service
    try:
        Empleados=[61, 999,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60 ]
        for empleado in Empleados:
            response = client.service.Execute(Idempleado=empleado )# Example parameter)
            print(f"Response from web service for Idempleado {empleado}:", response)
        #   
        
        

        
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    main()