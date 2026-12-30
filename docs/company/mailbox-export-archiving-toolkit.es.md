# Toolkit de exportación y archivado de buzones de correo

**Sector**: pyme de servicios a empresas

**Periodo**: 06/2026, concluido

**Rol**: Head of IT, administrador de sistemas

**Tecnologías**: PowerShell, Exchange Online PowerShell, Microsoft Graph (verificación de licencia de solo lectura), Outlook clásico (automatización COM), archivos PST, SHA-256, rutas de red UNC

## Qué hacía falta

Dos buzones compartidos tenían el archivo en línea lleno. Para liberar espacio hay que borrar, y antes de borrar hace falta una copia estática de todo el contenido, buzón principal y archivo, de la que se pueda decir con certeza que está completa. Casi todo el trabajo está en esa certeza.

## El camino previsto y el recorrido

El método previsto era la exportación en el servidor mediante eDiscovery: se lanza la solicitud y el servicio prepara los archivos, sin pasar por el ordenador de nadie. Una verificación de la licencia en solo lectura confirmó que con la disponible no era viable. Exporté entonces desde el cliente, con Outlook clásico manejado por COM, que es más lento y más frágil pero produce los mismos archivos PST.

La fragilidad apareció en las carpetas grandes. Los flujos largos desde el archivo en línea se cortaban, y dividí esas carpetas por intervalo de fechas: si falla un tramo se repite ese tramo, no la carpeta entera. La automatización COM trajo sus propios problemas, errores de arranque y archivos temporales que limpiar, que los scripts gestionan.

```mermaid
flowchart TD
    A["Estado de los buzones en solo lectura"] --> B{"¿Exportación en servidor viable?"}
    B -->|"no, por la licencia"| C["Exportación desde Outlook clásico"]
    C --> D["Carpetas grandes divididas por fechas"]
    D --> E["Archivos PST"]
    E --> F{"¿Recuentos iguales por carpeta?"}
    G["Recuentos en el servidor"] --> F
    F -->|"no"| C
    F -->|"sí"| H["Copia en red con SHA-256"]
    H --> I["Vaciado: fase separada y manual"]
```

## Cómo se sabe que ha terminado

Un archivo PST que ha dejado de crecer parece completo. Puede estarlo, o puede que la exportación se parara a la mitad y dejara un archivo estable, que se abre con normalidad y al que le falta parte del correo. El tamaño, por tanto, no prueba nada.

La prueba la busqué en los recuentos. En cada archivo conté los elementos carpeta por carpeta y los comparé con los que declara el servidor, descontando los que no se pueden exportar. La comparación por carpeta dice además dónde falta algo, mientras que un total único solo diría que falta, y bastarían unos pocos elementos no exportables para que pareciera erróneo siendo correcto.

La copia al almacenamiento de red lleva una verificación distinta, porque el riesgo es distinto: ahí el archivo ya está completo y solo puede dañarse en la transferencia. Basta con comparar la huella SHA-256 antes y después.

## Los scripts no borran

Los scripts de PowerShell son paramétricos, están separados por responsabilidad y son idempotentes, es decir, se pueden volver a lanzar tras una interrupción sin causar daños. Leen y exportan, y ninguno sabe vaciar un buzón. El borrado es una fase aparte, manual, descrita en una guía que requiere su propia autorización. Dejarlo fuera del código elimina el peor error posible, un parámetro equivocado que borra en vez de copiar.

Un buzón contiene datos personales de quienes han escrito a esa dirección, así que después de la exportación documenté también la conformidad de la operación con el RGPD. Del procedimiento saqué una skill reutilizable, con su verificación de conformidad.

## Resultado

La exportación terminó en junio de 2026 con los recuentos coincidentes por carpeta y las huellas verificadas tras la copia. El runbook y los scripts se pueden usar en otros buzones cambiando los parámetros.
