1. ¿Qué responsabilidad asume cada uno de los tres componentes del MVC en esta aplicación?

Modelo (Models)
Este contiene la entidad Producto y encapsula tanto la estructura de datos (atributos id, nombre, precio) como la lógica de acceso a datos (la lista _productos como almacenamiento, y los métodos de clase listar_todos() y agregar()). Es el componente que sabe qué es un producto y cómo se gestiona la colección de productos.

Vista (templates)
Se encarga exclusivamente de la presentación visual. Reciben datos ya procesados desde el controlador y los renderizan como HTML. Utilizan herencia de plantillas (con {% extends "base.html" %}) para reutilizar la estructura común, y no contienen lógica de negocio: solo iteran sobre los datos y los muestran con formato.

Controlador (controllers)
El controlador actúa como intermediario entre el usuario y el sistema. Recibe las peticiones HTTP a través de las rutas definidas con el Blueprint, invoca los métodos del modelo para obtener o modificar datos, y selecciona la plantilla adecuada para generar la respuesta. No contiene lógica de negocio ni construye HTML directamente.

2. ¿Qué ventajas aporta el uso de Blueprints frente a registrar todas las rutas en app.py?

Los Blueprints permiten organizar las rutas en módulos independientes según su funcionalidad. Por ejemplo, todas las rutas de productos estan en producto_controller.py. Además, el proyecto se vuelve más escalable, al permitir que distintos desarrollares puedan trabajar en Blueprints diferentes sin generar conflictos en un archivo central. Por último, el uso de Blueprints también permite que el archivo app.py sea más limpio y solo se encargue de crear la app.


3.	¿Dónde queda mezclado el acceso a datos con la lógica del modelo? ¿Por qué podría ser un problema?

El acceso a datos sigue mezclado dentro de la clase Producto, ya que la lista _productos y las operaciones para agregar o listar productos están dentro del mismo modelo.
Esto puede ser un problema porque el modelo depende directamente de cómo se almacenan los datos. Si se cambia a una base de datos real, habría que modificar el modelo completo.