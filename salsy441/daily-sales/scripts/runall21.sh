cd "$(dirname "$0")"
bash build21.sh 1 sales-psychology > b21-1.log 2>&1
bash build21.sh 2 answer-customer-concerns > b21-2.log 2>&1
bash build21.sh 3 make-money-as-beginner > b21-3.log 2>&1
echo ALLDONE > b21-done.log
