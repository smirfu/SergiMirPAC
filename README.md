README

# PAC 4

=====================================================
Autor:		    Sergi Mir Fuster
Assignatura:	Programació per a la ciència de dades        
Curs:		    2025-2026 2n semestre
=====================================================

El programa de la PAC 4 consisteix en l'execució d'una sèrie d'exercicis que extreuen,
depuren, analitzen, relacionen i presenten dades vinculades a les temporades de 1995 a
2025 de la Primera Divisó d'Espanya de futbol, també coneguda com a LaLiga.

## ESTRUCTURA I ORGANITZACIÓ DE LES CARPETES

``` text   
SergiMirPAC	
├── src/
│   ├── main.py                 # Fitxer principal. Executa els diferents exercicis de la PAC
│   ├── exercises/              # Directori que conté els arxius python amb les funcions dels
│   │   │                       diferents exercicis
│   │   ├── ex1.py	
│   │	├── ex2.py		
│   │	├── ex3.py		
│   │	├── ex4.py		
│   │	├── ex5.py		
│   │	├── ex6.py		
│   │	└── ex7.py		
│   ├── data/                   # Directori amb el dataset de LaLiga
│   │   └── LaLiga_Matches.csv
│   └── img/                    # Directori amb les imatges generades de gràfics
├── tests/                      # Directori pels tests dels codis
│   └── test_ex6.py 		
├── doc/                        # Directori amb la Documentació generada
│   ├── main.html 	 
│   ├── ex1.html 	 
│   ├── ex2.html 	 
│   ├── ex3.html 	 
│   ├── ex4.html 	 
│   ├── ex5.html 	 
│   ├── ex6.html  
│   └── ex7.html 	
├── screenshots/                # Directori amb captures de pantalla on es comprova l'autoria
│                               de la PAC.
├── requirements.txt            # Arxiu amb les llibreries necessàries per executar els codis
├── README.md                   # Arxiu amb informació sobre el projecte, com executar-lo,
│                               com comprovar el linting, generar la documentació i executar
│                               els tests.
└── LICENSE                     # Fitxer de llicència
```

## INSTAL·LACIÓ DEL PROJECTE

Situar-se a directori del projecte:

```bash
cd SergiMirPAC
```

Crear l'entorn virtual:

```bash
python -m venv .venv
```

Activar l'entorn virtual:

```bash
.venv\Scripts\Activate.ps1
```

Actualitzar pip i instal·lar les dependències requerides pel codi:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## EXECUCIÓ DEL PROJECTE

Situar-se a directori del codi font:

```bash
cd src
```

Executar el programa principal. X és el nombre d'exercicis que s'executaran en ordre:
    
```bash
python main.py -ex X
```

## COMPROVACIÓ DE L'ANÀLISI ESTÀTICA (LINTING)

Executar pylint sobre els fitxers (Exemple amb main.py i ex1.py):

```bash
pip install pylint
pylint main.py exercises
```

## COMPROVACIÓ DELS TESTS

Situar-se al directori de tests:

```bash
cd ../tests
```

Assegurar-se que es busquen els arxius a la carpeta font:

```bash
$env:PYTHONPATH = "../src" 
```

Instal·lar el mòdul i executar els tests:

```bash
pip install pytest
python -m pytest test_ex6.py
```

## GENERACIÓ DE LA DOCUMENTACIÓ

Situar-se al directori de documentació:

```bash
cd ../doc
```

Assegurar-se que es busquen els arxius a la carpeta font:

```bash
$env:PYTHONPATH = "../src"
```

Executar pydoc per generar HTML per a cada codi, buscant al directori src/:

```bash
python -m pydoc -w main exercises.ex1 exercises.ex2 exercises.ex3 exercises.ex4 exercises.ex5 exercises.ex6 exercises.ex7
```

## COMANDES PER PUJAR EL PROJECTE A GITHUB

Situar-se al directori principal del projecte:

```bash
cd SergiMirPAC
```

Configurar el repositori local:

```bash
git init
```

Afegir tots els fitxers del projecte:

```bash
git add .
```

Crear el primer commit:

```bash
git commit -m "Primer commit PAC4"
```

Crear un repositori buit a GitHub i copiar-ne l'URL. Exemple amb HTTPS:

```bash
git remote add origin https://github.com/usuari/SergiMirPAC.git
```

Canviar el nom de la branca principal a main:

```bash
git branch -M main
```

Pujar el projecte a GitHub

```bash
git push -u origin main
```