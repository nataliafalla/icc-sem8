12.	¿Qué cambios habría que hacer si se decide migrar a una base de datos PostgreSQL? ¿Qué capa cambia y cuáles permanecen iguales?

Sería necesario modificar la capa de acceso a datos (repositorio). Se tendría que crear una nueva clase que implemente los mismos métodos pero usando consultas SQL en lugar de manipular una lista en memoria. Las demás capas permanecerían iguales (models, service, controller y templates).

13.	¿Por qué el servicio recibe el repositorio por parámetro en su constructor? ¿Qué patrón se está aplicando?

El servicio recibe el repositorio por parámetro para que no dependa directamente de una implementación específica. Así se puede cambiar fácilmente el repositorio por otro distinto, por ejemplo uno que use PostgreSQL o archivos JSON.

El patrón aplicado es la inyección de dependencias, relacionado con el principio de inversión de dependencias, ya que el servicio depende de una abstracción y no de un componente fijo.

14.	¿Cómo facilitaría esta arquitectura escribir pruebas automatizadas?

La arquitectura en capas facilita las pruebas automatizadas porque cada capa puede probarse de forma aislada.
1. Pruebas del repositorio: se puede verificar que los métodos listar(), obtener() y agregar() funcionan correctamente sin necesidad de levantar Flask ni un navegador.

2. Pruebas del servicio: la inyección de dependencias, se puede crear un repositorio falso (mock) con datos controlados y pasárselo al servicio. Así se prueban las validaciones y la lógica de negocio sin depender del almacenamiento real. Por ejemplo, se puede verificar que crear_producto("", 100) lanza un ErrorValidacion sin tocar ninguna base de datos.

3. Pruebas del controlador: usando el cliente de pruebas de Flask (app.test_client()), se pueden simular peticiones HTTP y verificar que el controlador responde correctamente, devuelve los códigos de estado esperados y renderiza las plantillas adecuadas.


15.	¿Qué riesgos tendría seguir usando una variable global servicio en el controlador en un entorno con muchos usuarios concurrentes?

Usar una variable global puede generar problemas de concurrencia cuando varios usuarios acceden al sistema al mismo tiempo. Diferentes peticiones podrían modificar los mismos datos simultáneamente y causar inconsistencias o comportamientos inesperados.
También dificulta la escalabilidad y el testing, porque todos los usuarios comparten la misma instancia del servicio y del repositorio.