# Solución: Error 400 en Filtro de PocketBase - Sintaxis Correcta de Filtros

## Información Encontrada

La solución se encontró consultando la documentación oficial de PocketBase en el archivo local:
`/home/daniel/tron/programas/proyectos_principales/proyecto_pizza/pkd/Documentacion/site-master/static/old/docs/api-records/index.html`

Específicamente, se encontró la información sobre la sintaxis de filtros en la sección titulada "API rules and filters", que detalla cómo construir expresiones de filtro correctamente.

## Análisis del Problema

El problema ocurrió al intentar verificar si un registro ya existe mediante una petición `GET` a la colección `knowledge_base_mirror` usando un filtro por el campo `anchor_uuid`. La petición fallaba con error `400 Bad Request` debido a una sintaxis incorrecta en el parámetro `filter`.

### Código Problemático Original:

```javascript
const filterValue = `anchor_uuid = "${anchorUuid}"`;
```

## Detalles de la Solución

Según la documentación oficial de PocketBase encontrada en el archivo local:

1. **Operador de Igualdad**: El operador `=` se utiliza para igualdad exacta
2. **Uso de Comillas**: Para valores de tipo string, **se deben usar comillas simples (`'`)** en lugar de comillas dobles (`"`)
3. **Sintaxis Correcta**: La documentación muestra ejemplos como `filter=(title~'abc' && created>'2022-01-01')`
4. **Codificación de URL**: La codificación de URL con `encodeURIComponent` es correcta, pero la sintaxis interna del filtro debe seguir las reglas de PocketBase

## Solución Aplicada

El problema estaba en el uso de comillas dobles (`"`) en lugar de comillas simples (`'`) para los valores string en la expresión de filtro. La documentación de PocketBase especifica claramente que se deben usar comillas simples para los valores string en las expresiones de filtro.

### Código Corregido:

```javascript
// Solución basada en la documentación oficial de PocketBase
// Encontrada en: /home/daniel/tron/programas/proyectos_principales/proyecto_pizza/pkd/Documentacion/site-master/static/old/docs/api-records/index.html
//
// La documentación muestra que para valores string en filtros se deben usar comillas simples
// Ejemplo de la documentación: filter=(title~'abc' && created>'2022-01-01')

async function upsertToPocketbase(pbAxios, anchorUuid, payload) {
    const collectionUrl = `http://pocketbase:8090/api/collections/knowledge_base_mirror/records`;

    try {
        log('INFO', `Buscando registro en PocketBase con anchor_uuid: ${anchorUuid}`);

        // Corrección: Usar comillas simples en lugar de dobles para el valor del filtro
        // Antes: const filterValue = `anchor_uuid = "${anchorUuid}"`;
        // Después:
        const filterValue = `anchor_uuid='${anchorUuid}'`;
        const searchUrl = `${collectionUrl}?filter=${encodeURIComponent(filterValue)}`;

        // Esta petición GET debería funcionar correctamente con la sintaxis corregida
        const searchResponse = await pbAxios.get(searchUrl);

        // ... el resto de la lógica ...
    } catch (error) {
        log('ERROR', 'Error durante el UPSERT a PocketBase.', {
            status: error.response?.status,
            data: error.response?.data,
            message: error.message
        });
        return null;
    }
}
```

## Explicación Detallada

La documentación oficial de PocketBase revela que la sintaxis correcta para los filtros requiere:

- **Comillas simples para strings**: En lugar de `"...valor..."`, se debe usar `'...valor...'`
- **Operadores válidos**: El operador `=` es correcto para igualdad exacta
- **Sin espacios innecesarios**: Aunque no es estrictamente necesario, eliminar espacios alrededor del operador puede mejorar la compatibilidad

La URL resultante ahora será algo como: `http://pocketbase:8090/api/collections/knowledge_base_mirror/records?filter=anchor_uuid%3D'e8c81f57-52e5-a80a-0134-22b129519831'` en lugar de usar comillas dobles, lo cual era la causa del error 400.