# 🧩 Mini Proyecto 1 — Registro de usuarios únicos (con sets)

Este ejercicio está diseñado para poner en práctica lo aprendido sobre **sets en Python**, utilizando el método de aprendizaje **MEGA + 4D**.

---

## ✅ Objetivo

Pedir al usuario que introduzca nombres por consola:
- Guardarlos en un `set` (sin duplicados)
- Mostrar el contenido tras cada entrada
- Permitir eliminar nombres introduciendo `borrar nombre`
- Finalizar escribiendo `fin` y mostrar los nombres únicos ordenados

---

## 📚 Método MEGA aplicado

| Nivel | Acción                          | Dominado ✅ |
|-------|----------------------------------|-------------|
| M     | Memorizar qué es un set         | ✅          |
| E     | Entender cómo funciona `add()`, `discard()` y el bucle `while` | ✅ |
| G     | Generalizar el uso de sets para guardar datos sin duplicados | ✅ |
| A     | Enseñar explicando cada línea   | ✅ (con ayuda de Bytegis) |

---

## 🎯 Método 4D — Aprendizaje acelerado

### 1. DEFINIR (para un niño de 10 años)
Un `set` es como una caja mágica donde puedes meter nombres, pero **solo deja uno de cada tipo**. Si metes dos “Ana”, solo se queda con una. Y **no le importa el orden**.

---

### 2. PROFUNDIZAR (versión técnica)
- Los `sets` no tienen índice
- Están basados en tablas de hash
- `add()` añade elementos
- `discard()` elimina sin error
- `sorted(set)` devuelve una lista ordenada
- `continue` salta al siguiente ciclo del bucle
- `.startswith("borrar ")` permite detectar comandos

---

### 3. DEBUGGING — Errores comunes evitados
- Usar `remove()` en vez de `discard()` → puede dar error
- Añadir “fin” al set por error → solucionado comprobando antes
- Confundir `print()` con `input()` → superado con lógica
- Sobrescribir variables (`usuario`) → evitado usando `usuarios` (plural)

---

### 4. DESPLEGAR (aplicaciones reales)
- Control de asistencia sin duplicados
- Registro de emails únicos
- Detección de repetidos en formularios
- Bot de Discord para gestionar listas limpias

---

### ✅ Checklist de dominio

- [x] Crear y usar un set
- [x] Recorrerlo con `for`
- [x] Eliminar con `discard()`
- [x] Detectar comandos con `startswith()`
- [x] Mostrar resultados ordenados con `sorted()`

---

### 🧠 Analogía final

> Un `set` es como una **fiesta VIP** con portero.  
> Solo entra **una vez cada persona**, no importa cuándo llegó.  
> Si dices “borrar”, el portero los echa amablemente sin montar lío.

---

> Proyecto completado el 6 de agosto de 2025  
> Por: **Sergio (aka Rioja)** con ayuda de **Bytegis, IA de confianza**
