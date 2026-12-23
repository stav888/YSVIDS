cd "$(dirname "$0")"
bash build22.sh 1 tell-buyer-the-flaw > b22-1.log 2>&1
bash build22.sh 2 more-products > b22-2.log 2>&1
bash build22.sh 3 side-hustle-repeat-buyers > b22-3.log 2>&1
echo ALLDONE > b22-done.log
