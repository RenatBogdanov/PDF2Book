# PDF2Book

**PDF2Book** es una utilidad ligera de Python que prepara documentos PDF para imprimirlos como folletos encuadernados con grapas (saddle stitch).

Reordena las páginas para la imposición de un folleto e inserta páginas en blanco cuando es necesario, de modo que el número total de páginas sea múltiplo de cuatro.

[English](README.md) · [Русский](README.ru.md) · [Español](README.es.md)

## Características

- Orden correcto de las páginas para imprimir folletos.
- Relleno automático hasta el siguiente múltiplo de cuatro.
- Conservación de los metadatos del PDF original.
- Compatibilidad con archivos PDF protegidos por contraseña.
- Escritura atómica del resultado para reducir el riesgo de archivos incompletos.
- Mensajes de error claros y códigos de salida distintos de cero para scripts.

## Requisitos

- Python 3.10 o posterior.
- La biblioteca [pypdf](https://pypi.org/project/pypdf/).

## Instalación

Instalación desde el código fuente:

```bash
git clone https://github.com/RenatBogdanov/PDF2Book.git
cd PDF2Book
python -m pip install .
```

También puedes instalar la dependencia por separado:

```bash
python -m pip install -r requirements.txt
```

## Uso

```bash
pdf2book input.pdf booklet.pdf
```

También puedes ejecutar el script directamente, sin instalar el paquete:

```bash
python pdf2book.py input.pdf booklet.pdf
```

Para un PDF cifrado:

```bash
pdf2book input.pdf booklet.pdf --password "your-password"
```

Consulta todas las opciones disponibles:

```bash
pdf2book --help
```

## Cómo funciona la imposición

Para un documento de ocho páginas, el PDF resultante utiliza esta secuencia:

| Hoja | Cara | Página izquierda | Página derecha |
| --- | --- | ---: | ---: |
| 1 | Exterior | 8 | 1 |
| 1 | Interior | 2 | 7 |
| 2 | Exterior | 6 | 3 |
| 2 | Interior | 4 | 5 |

La secuencia resultante es `8, 1, 2, 7, 6, 3, 4, 5`. Si el documento original tiene cinco páginas, se añadirán tres páginas en blanco para completar ocho.

> **Nota:** PDF2Book solo cambia el orden de las páginas. No coloca varias páginas del documento en una misma hoja física (diseño N-up) ni ajusta su escala al tamaño del papel. En la configuración de la impresora, activa la impresión a doble cara y selecciona la opción de volteo adecuada (a menudo, por el borde corto). La configuración exacta depende de la impresora y del controlador.

## Desarrollo y pruebas

Instala el proyecto en modo editable:

```bash
python -m pip install -e .
```

Ejecuta las pruebas:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions ejecuta las pruebas con Python 3.10, 3.11 y 3.13.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo [LICENSE](LICENSE).
