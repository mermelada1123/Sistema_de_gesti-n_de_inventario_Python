usuario = "Bodeguero_trabajolico"
contraseña = "super_segura"

martillos = []
for i in range(3):
    ingresa_usuario = input("Ingrese su usuario: ")
    ingresa_contraseña = input("Ingrese clave: ")

    if usuario==ingresa_usuario and contraseña==ingresa_contraseña:
        
        while True:
            
            print(f"""
            ===========================================================
            😊 Bienvenido al sistema de gestión de inventario (FIFO)😊
                  Inventarios Plus, su solución tecnológica.
            🔨🔨🔨🔨🔨🔨🔨Inventario de martillos🔨🔨🔨🔨🔨🔨🔨
            ===========================================================
            

            1.- Registrar compra al proveedor.
            2.- Registrar venta de mercaderia.
            3.- Registrar devolución al proveedor.
            4.- Registrar devolución de cliente.
            5.- Mostrar Stock de inventario.
            6.- Ajuste de inventario por mermas.
            7.- Salir del sistema.
            """)
            
            opcion =input("Ingrese la opción que desea realizar: ")
            
            if opcion =="1":
                print(" 📥 Entrada de mercadería por compras")
                                
            elif opcion =="2":
                print(" 📤 Salida de mercadería por ventas")
                
            elif opcion =="3":
                print(" 🤦‍♀️ Salida de mercadería por nota de crédito")
                
            elif opcion =="4":
                print(" 🪃 Entrada de mercadería por nota de crédito")
                
            elif opcion =="5":
                print(" 📲 Inventario y costo actual")
                
            elif opcion =="6":
                print(" 🔧 Ajustes de Inventario")
                
            elif opcion =="7":
                print(" 😊 Gracias por operar con Inventarios Plus.")
                break
            else:
                print(" ❌ Ingrese una opción válida, sólo numeros del 1-7")
            
                
                
            
            
            
        break#(este break romple el ciclo for que pide la contraseña, se ubica en la respuesta verdadera de ese if)
            
    else: 
        print(f" ⚠️  Usuario y/o ontraseña incorrecta, le quedan {2-i} intentos")
else:
    print(" ❌ Ha excedido el limite de intentos permitidos")







