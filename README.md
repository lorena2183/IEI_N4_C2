
## Evaluación 3: CRUD web con vistas basadas en clases (CBV)

Se implementó el CRUD completo (ListView, DetailView, CreateView, UpdateView y DeleteView) para las
5 entidades del modelo. No se omitió ninguna vista.

| Entidad | Lista | Detalle | Crear | Editar | Eliminar |
|---|---|---|---|---|---|
| Usuario | `/diario_personal/usuarios/` | `.../usuarios/<id>/` | `.../usuarios/nuevo/` | `.../usuarios/<id>/editar/` | `.../usuarios/<id>/eliminar/` |
| Categoría | `/diario_personal/categorias/` | `.../categorias/<id>/` | `.../categorias/nueva/` | `.../categorias/<id>/editar/` | `.../categorias/<id>/eliminar/` |
| Etiqueta | `/diario_personal/etiquetas/` | `.../etiquetas/<id>/` | `.../etiquetas/nueva/` | `.../etiquetas/<id>/editar/` | `.../etiquetas/<id>/eliminar/` |
| EntradaDiario | `/diario_personal/entradas/` | `.../entradas/<id>/` | `.../entradas/nueva/` | `.../entradas/<id>/editar/` | `.../entradas/<id>/eliminar/` |
| HistorialEntrada | `/diario_personal/historial/` | `.../historial/<id>/` | `.../historial/nuevo/` | `.../historial/<id>/editar/` | `.../historial/<id>/eliminar/` |

- **Formularios:** todos son `ModelForm` definidos en `diario_personal/forms.py`, con campos explícitos y widgets
  (TextInput, EmailInput, PasswordInput, DateInput, TimeInput, NumberInput, Select, SelectMultiple, Textarea).
- **Vista pública:** solo la página de bienvenida (`/`). El resto exige sesión.
- **Eliminación:** siempre pasa por una página de confirmación previa.
- **Navegación:** menú superior y botones Ver / Editar / Eliminar / Volver entre pantallas.
- **API REST:** se mantiene sin cambios bajo `/diario_personal/<Modelo>/`.
- **Scripts SQL:** carpeta `scripts_sql/`.
