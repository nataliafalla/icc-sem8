1.	¿Qué responsabilidades distintas conviven en el archivo app.py?

En el archivo app.py conviven al menos cuatro responsabilidades:
- Configuración de la aplicación: la creación de la instancia Flask y la ejecución del servidor (app = Flask(__name__), app.run(debug=True))
- Almacenamiento de datos: la lista productos actúa como una bsae de datos en memoria
- Lógica de negocio: la generación de IDs, la conversión de tipos y las reglas sobre cómo se crean o manipulan los productos estan dentro de las propias funciones de ruta.
- Presentación (vista): el HTML se encuentra dentro de las funcionas, mezclando la capa visual con la lógica.

2.	¿Qué problemas podría enfrentar un equipo de cinco personas trabajando sobre este código?

Si varias personas trabajan sobre el mismo archivo podrían ocurrir muchos conflictos al modificar el código al mismo tiempo. Además, encontrar errores sería más complicado porque toda la aplicación está mezclada en un solo lugar.

También sería difícil reutilizar partes del sistema y agregar nuevas funcionalidades sin afectar otras secciones del código.

3.	¿Qué ocurre si se desea cambiar el almacenamiento de una lista en memoria a una base de datos?

Si se quisiera migrar de la lista en memoria a una base de datos real, habría que modificar directamente las funciones de ruta, ya que el acceso a datos está incrustado dentro de ellas. 
- La variable productos (la lista) tendría que ser reemplazada por consultas SQL o llamadas a un ORM.
- La función listar_productos() necesitaría un SELECT * FROM productos en lugar del ciclo for sobre la lista.
- La función agregar_producto() necesitaría un INSERT INTO en vez de productos.append(nuevo).
- La generación de IDs (len(productos) + 1) tendría que delegarse a la base de datos (autoincremento).

4.	¿Cómo se realizarían pruebas unitarias sobre la lógica de productos sin levantar el servidor?

Sería difícil realizar pruebas unitarias porque la lógica de productos depende directamente de Flask y de las rutas HTTP. Para probar si un producto se agrega correctamente, sería necesario simular una petición HTTP completa usando el cliente de pruebas de Flask (app.test_client()), lo cual convierte la prueba en una prueba de integración, no unitaria.

Para poder escribir verdaderas pruebas unitarias, habría que extraer la lógica de negocio en funciones o clases independientes que no dependan de Flask ni del contexto HTTP, de modo que se puedan invocar directamente desde el código de prueba pasándoles los datos como parámetros.