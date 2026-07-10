usuario = "Bodeguero_trabajolico"
contraseña = "super_segura"

martillos = []
for i in range(3):
    ingresa_usuario = input("Ingrese su usuario: ")
    ingresa_contraseña = input("Ingrese clave: ")

    if usuario==ingresa_usuario and contraseña==ingresa_contraseña:
        while True:
            print(f"""
            -----------------------------------------------------------
            😊 Bienvenido al sistema de gestion de inventario (FIFO)😊
            🔨🔨🔨🔨🔨🔨🔨Inventario de martillos🔨🔨🔨🔨🔨🔨🔨
            ------------------------------------------------------------

            1.- Registrar compra al proveedor.
            2.- Registrar venta de mercaderia.
            3.- Registrar devolución al proveedor.
            4.- Registrar devolución de cliente.
            5.- Mostrar Stock.
            6.- Mostrar valor del inventario.
            """)
        else: 
            print("Usuario y/o contraseña incorrecta")
else:
    print("ha excedido el limite de intentos permitidos")






print(type(martillos))
compra = input("ingrese cantidad comprada: ")
