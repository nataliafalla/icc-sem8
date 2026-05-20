# Conclusiones

A lo largo de este laboratorio se desarrolló una aplicación web con Flask evolucionando desde una estructura simple en un único archivo hasta una arquitectura basada en MVC y capas. Este proceso permitió comprender cómo la organización del código influye directamente en el mantenimiento, escalabilidad y calidad del software.

En la primera actividad se trabajó con una aplicación  donde las rutas, lógica, datos y presentación estaban mezclados en un mismo archivo. Aunque esta estructura funciona para proyectos pequeños o prototipos rápidos, se identificaron problemas importantes como el alto acoplamiento, la dificultad para trabajar en equipo y la poca facilidad para realizar pruebas o modificar el sistema.

En la segunda actividad se aplicó el patrón MVC, separando la aplicación en modelos, vistas y controladores. Gracias a esto, el código se volvió más organizado y legible. Además, el uso de Blueprints permitió modularizar las rutas y mejorar la estructura general del proyecto, facilitando futuras ampliaciones.

Finalmente, en la tercera actividad se implementó una arquitectura en capas incorporando repositorios, servicios y manejo de excepciones. Esta separación permitió desacoplar completamente la lógica de negocio del acceso a datos y de la presentación. También se añadieron validaciones y manejo de errores, logrando una aplicación más robusta y preparada para crecer o migrar a tecnologías como bases de datos reales.

En conclusión, el laboratorio permitió comprender la importancia de la separación de responsabilidades y cómo patrones como MVC y arquitectura en capas ayudan a construir aplicaciones más mantenibles, escalables y fáciles de probar. Además, se evidenció que una buena arquitectura no solo mejora la calidad técnica del software, sino también el trabajo colaborativo y la evolución futura del proyecto.