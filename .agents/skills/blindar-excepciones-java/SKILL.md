---
name: blindar-excepciones-java
description: >-
  Guia y valida el manejo seguro de excepciones en codigo Java. Usala siempre que
  se cree, edite o revise codigo Java que capture, lance o propague excepciones,
  o cuando se trabaje con recursos AutoCloseable.
---

# Blindar Excepciones en Java

Aplica estas reglas en toda creacion o modificacion de archivos `.java` para mantener
un manejo de errores seguro, especifico y comprensible.

## Reglas obligatorias

1. **Usar `try-catch-finally` correctamente**
   - Encierra en `try` unicamente las instrucciones que pueden fallar.
   - Usa `finally` cuando necesites ejecutar limpieza, cierre manual o registro de
     finalizacion que deba correr tanto si hubo exito como si ocurrio una excepcion.

2. **Capturar excepciones especificas**
   - Captura siempre el tipo de excepcion mas concreto posible (por ejemplo:
     `NumberFormatException`, `ArithmeticException`, `IllegalArgumentException`,
     `IllegalStateException`, `IOException`).
   - Lanza excepciones estandar con mensajes descriptivos cuando se incumpla una
     precondicion o rango valido (`throw new IllegalArgumentException("...")`).

3. **Prohibido silenciar errores con `catch` vacios**
   - Nunca dejes un bloque `catch (...) {}` vacio ni con solo comentarios.
   - Todo bloque `catch` debe informar el error con un mensaje comprensible,
     registrarlo, recuperarse de forma explicita o relanzar la excepcion adecuada.

4. **Prohibido capturar `Throwable` o `Error`**
   - No utilices `catch (Throwable ...)` ni `catch (Error ...)`, tampoco en bloques
     multi-catch.
   - `Error` representa fallos graves de la JVM (por ejemplo, `OutOfMemoryError`)
     que la aplicacion no debe intentar ocultar ni recuperar.

5. **Usar `try-with-resources` para recursos `AutoCloseable`**
   - Cuando un recurso implemente `AutoCloseable` (o `Closeable`), declaralo en la
     cabecera `try (Recurso r = ...)` para garantizar su cierre automatico incluso
     si ocurre una excepcion.

6. **Mensajes claros y preservacion de estructura**
   - Proporciona mensajes de error comprensibles que indiquen que fallo y, cuando
     sea util, el valor o contexto involucrado.
   - Conserva las firmas, nombres de metodos y comportamiento esperado del proyecto.

## Verificacion antes de finalizar

1. Confirma que no existan bloques `catch (...) {}` vacios (ni solo con comentarios).
2. Confirma que no existan capturas de `Throwable` ni `Error`.
3. Comprueba que todo recurso `AutoCloseable` use `try-with-resources`.
4. Compila el codigo modificado con `javac` y verifica que no haya errores.
5. Si el hook `.agents/validar-excepciones.py` devuelve `deny`, corrige el manejo de
   excepciones siguiendo las reglas anteriores antes de reintentar la edicion.
