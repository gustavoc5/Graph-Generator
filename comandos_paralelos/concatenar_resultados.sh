#!/bin/bash
# SCRIPT PARA CONCATENAR RESULTADOS DE TODAS AS SEEDS

MAIN_DIR=""
echo "Concatenando resultados..."

# CONCATENAÇÃO EXPERIMENTO CONVENCIONAL
echo "Concatenando experimento Convencional..."
cat > ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv << 'EOF'
gerador,tipo,numV,numA,seed,estrategia_arestas,preferencia_densidade,numC,num_grafos_gerados
EOF

if [ -f ${MAIN_DIR}/resultados/exp_convencional/2700001/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/2700001/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 2700001 (Convencional): OK"
else
    echo "Seed 2700001 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/3170702080/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/3170702080/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 3170702080 (Convencional): OK"
else
    echo "Seed 3170702080 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/3548644859/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/3548644859/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 3548644859 (Convencional): OK"
else
    echo "Seed 3548644859 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1033592630/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1033592630/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1033592630 (Convencional): OK"
else
    echo "Seed 1033592630 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/9263589860/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/9263589860/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 9263589860 (Convencional): OK"
else
    echo "Seed 9263589860 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1883634842/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1883634842/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1883634842 (Convencional): OK"
else
    echo "Seed 1883634842 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/7648101510/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/7648101510/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 7648101510 (Convencional): OK"
else
    echo "Seed 7648101510 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1502014705/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1502014705/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1502014705 (Convencional): OK"
else
    echo "Seed 1502014705 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/7214842310/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/7214842310/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 7214842310 (Convencional): OK"
else
    echo "Seed 7214842310 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/2606453957/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/2606453957/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 2606453957 (Convencional): OK"
else
    echo "Seed 2606453957 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/4194499680/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/4194499680/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 4194499680 (Convencional): OK"
else
    echo "Seed 4194499680 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/2779365847/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/2779365847/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 2779365847 (Convencional): OK"
else
    echo "Seed 2779365847 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1094121244/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1094121244/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1094121244 (Convencional): OK"
else
    echo "Seed 1094121244 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1090525961/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1090525961/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1090525961 (Convencional): OK"
else
    echo "Seed 1090525961 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/3310223418/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/3310223418/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 3310223418 (Convencional): OK"
else
    echo "Seed 3310223418 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/604827988/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/604827988/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 604827988 (Convencional): OK"
else
    echo "Seed 604827988 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1549035388/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1549035388/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1549035388 (Convencional): OK"
else
    echo "Seed 1549035388 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/795578792/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/795578792/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 795578792 (Convencional): OK"
else
    echo "Seed 795578792 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/182649370/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/182649370/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 182649370 (Convencional): OK"
else
    echo "Seed 182649370 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1127200130/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1127200130/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1127200130 (Convencional): OK"
else
    echo "Seed 1127200130 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/332728275/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/332728275/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 332728275 (Convencional): OK"
else
    echo "Seed 332728275 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1477598055/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1477598055/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1477598055 (Convencional): OK"
else
    echo "Seed 1477598055 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1157679575/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1157679575/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1157679575 (Convencional): OK"
else
    echo "Seed 1157679575 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/3489403805/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/3489403805/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 3489403805 (Convencional): OK"
else
    echo "Seed 3489403805 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/359655529/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/359655529/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 359655529 (Convencional): OK"
else
    echo "Seed 359655529 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/3107219804/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/3107219804/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 3107219804 (Convencional): OK"
else
    echo "Seed 3107219804 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/911079554/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/911079554/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 911079554 (Convencional): OK"
else
    echo "Seed 911079554 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/1642444692/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/1642444692/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 1642444692 (Convencional): OK"
else
    echo "Seed 1642444692 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/3959116112/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/3959116112/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 3959116112 (Convencional): OK"
else
    echo "Seed 3959116112 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_convencional/2991474091/resultados_simples_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_convencional/2991474091/resultados_simples_completo.csv >> ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv
    echo "Seed 2991474091 (Convencional): OK"
else
    echo "Seed 2991474091 (Convencional): ARQUIVO NÃO ENCONTRADO"
fi

# CONCATENAÇÃO EXPERIMENTO POWER-LAW
echo "Concatenando experimento Power-Law..."
cat > ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv << 'EOF'
gerador,tipo,numV,gamma,seed,num_grafos_gerados
EOF

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/2700001/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/2700001/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 2700001 (Power-Law): OK"
else
    echo "Seed 2700001 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/3170702080/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/3170702080/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 3170702080 (Power-Law): OK"
else
    echo "Seed 3170702080 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/3548644859/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/3548644859/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 3548644859 (Power-Law): OK"
else
    echo "Seed 3548644859 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1033592630/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1033592630/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1033592630 (Power-Law): OK"
else
    echo "Seed 1033592630 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/9263589860/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/9263589860/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 9263589860 (Power-Law): OK"
else
    echo "Seed 9263589860 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1883634842/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1883634842/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1883634842 (Power-Law): OK"
else
    echo "Seed 1883634842 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/7648101510/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/7648101510/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 7648101510 (Power-Law): OK"
else
    echo "Seed 7648101510 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1502014705/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1502014705/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1502014705 (Power-Law): OK"
else
    echo "Seed 1502014705 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/7214842310/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/7214842310/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 7214842310 (Power-Law): OK"
else
    echo "Seed 7214842310 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/2606453957/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/2606453957/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 2606453957 (Power-Law): OK"
else
    echo "Seed 2606453957 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/4194499680/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/4194499680/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 4194499680 (Power-Law): OK"
else
    echo "Seed 4194499680 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/2779365847/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/2779365847/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 2779365847 (Power-Law): OK"
else
    echo "Seed 2779365847 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1094121244/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1094121244/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1094121244 (Power-Law): OK"
else
    echo "Seed 1094121244 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1090525961/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1090525961/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1090525961 (Power-Law): OK"
else
    echo "Seed 1090525961 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/3310223418/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/3310223418/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 3310223418 (Power-Law): OK"
else
    echo "Seed 3310223418 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/604827988/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/604827988/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 604827988 (Power-Law): OK"
else
    echo "Seed 604827988 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1549035388/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1549035388/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1549035388 (Power-Law): OK"
else
    echo "Seed 1549035388 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/795578792/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/795578792/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 795578792 (Power-Law): OK"
else
    echo "Seed 795578792 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/182649370/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/182649370/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 182649370 (Power-Law): OK"
else
    echo "Seed 182649370 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1127200130/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1127200130/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1127200130 (Power-Law): OK"
else
    echo "Seed 1127200130 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/332728275/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/332728275/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 332728275 (Power-Law): OK"
else
    echo "Seed 332728275 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1477598055/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1477598055/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1477598055 (Power-Law): OK"
else
    echo "Seed 1477598055 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1157679575/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1157679575/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1157679575 (Power-Law): OK"
else
    echo "Seed 1157679575 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/3489403805/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/3489403805/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 3489403805 (Power-Law): OK"
else
    echo "Seed 3489403805 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/359655529/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/359655529/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 359655529 (Power-Law): OK"
else
    echo "Seed 359655529 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/3107219804/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/3107219804/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 3107219804 (Power-Law): OK"
else
    echo "Seed 3107219804 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/911079554/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/911079554/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 911079554 (Power-Law): OK"
else
    echo "Seed 911079554 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/1642444692/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/1642444692/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 1642444692 (Power-Law): OK"
else
    echo "Seed 1642444692 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/3959116112/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/3959116112/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 3959116112 (Power-Law): OK"
else
    echo "Seed 3959116112 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

if [ -f ${MAIN_DIR}/resultados/exp_powerlaw/2991474091/resultados_powerlaw_completo.csv ]; then
    tail -n +2 ${MAIN_DIR}/resultados/exp_powerlaw/2991474091/resultados_powerlaw_completo.csv >> ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv
    echo "Seed 2991474091 (Power-Law): OK"
else
    echo "Seed 2991474091 (Power-Law): ARQUIVO NÃO ENCONTRADO"
fi

echo "Concatenação concluída!"
echo "Arquivos finais:"
echo "  - ${MAIN_DIR}/resultados/exp_convencional/resultados_simples_completo.csv"
echo "  - ${MAIN_DIR}/resultados/exp_powerlaw/resultados_powerlaw_completo.csv"
