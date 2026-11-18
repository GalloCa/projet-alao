# PROJET ALAO 

## Pré requis 
- OS : Windows avec WSL, macOS, Linux
- fastapi
- pandas
- uvicorn
- uvloop
- httptools

Pour installer les dépendances, placez vous dans  un environnement virtuel  (https://www.w3schools.com/python/python_virtualenv.asp) puis tapez la commande suivante :
pip install fastapi pandas uvicorn uvloop httptools

Rendre executable les scripts :
chmod +x request.sh
chmod +x quizz.sh

Lancer le logiciel :
python -m uvicorn main:api --reload

Lancer le quizz :
./quizz.sh
