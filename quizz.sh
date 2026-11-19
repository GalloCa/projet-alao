read -p 'Combien de questions ? ' nb_questions
bonnes_reponses=0
reponse=""

for ((i=1; i<=nb_questions; i++)); do
    donnee=$(curl -s -X POST 'http://localhost:8000/generate_quiz' -H "Content-Type: application/json" -d '{"level":"L1","categorie":["Demarche"],"number_of_questions":1}')
    question=$(jq -r '.quiz[0].question' <<< "$donnee")
    bonne=$(jq -r '.quiz[0].reponse' <<< "$donnee")
    repA=$(jq -r '.quiz[0].reponseA' <<< "$donnee")
    repB=$(jq -r '.quiz[0].reponseB' <<< "$donnee")
    repC=$(jq -r '.quiz[0].reponseC' <<< "$donnee")
    repD=$(jq -r '.quiz[0].reponseD' <<< "$donnee")
    com=$(jq -r '.quiz[0].commentaire' <<< "$donnee")

    echo
    echo "Q$i. $question"
    echo "A) $repA"; echo "B) $repB"; echo "C) $repC"; echo "D) $repD"
    reponse=""
    while [ "$reponse" != "A" ] && [ "$reponse" != "B" ] && [ "$reponse" != "C" ] && [ "$reponse" != "D" ]; do
        read -p 'Réponse (A, B, C ou D) : ' reponse
        reponse=$(echo "$reponse" | tr 'a-z' 'A-Z')
    done

    if [ "$bonne" = "$reponse" ]; then
        echo 'Bravo !'
        ((bonnes_reponses++))
    else
        echo "Dommage, la bonne réponse était $bonne"
        echo "$com"
    fi
done

echo
echo "Score : $bonnes_reponses/$nb_questions"