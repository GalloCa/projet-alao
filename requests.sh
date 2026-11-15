curl -X 'GET' 'http://localhost:8000/'

curl -X 'GET' 'http://localhost:8000/verify'

curl -X 'POST' -i \
  'http://localhost:8000/generate_quiz' \
  -H 'Content-Type: application/json' \
  -d '{
  "level": "L1",
  "categorie": ["Demarche"],
  "number_of_questions": 1
}'

curl -X 'POST' -i \
  'http://localhost:8000/create_question' \
  -H 'Content-Type: application/json' \
  -d '{
  "question": "Qui est Ariana Grande ?",
  "categorie": "Demarche",
  "niveau": "L1",
  "reponse": "D",
  "reponseA": "Une chanteuse",
  "reponseB": "Une actrice",
  "reponseC": "Une compositrice",
  "reponseD": "Réponse A, B et C"
}'
