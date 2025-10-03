<!-- 
11) Supervisor + Workers (jednoduše) Koncept

    Supervisor (1 uzel) = rozhoduje, komu úkol předat a v jakém pořadí.
    
    ##############################################
    Workeři/Agenti (samostatné uzly nebo tools):
    ################################################

        1) PDF Agent – dotazy do dokumentů (RAG přes Qdrant)

        2) Translation Agent – plynulé překlady

        3) Wikipedia Agent – krátké vysvětlivky pojmů (volitelně přes lokální/offline dump, jinak SerpAPI/Wikipedia API)

        4) SerpAPI/Web Agent – obecné vyhledávání (volitelně)

        5) RAG + Qdrant Agent – společný retriever/kontejst builder pro PDF/DOCX/XLSX

        6) Chat Agent – default odpověď mimo RAG/Translate

Paměť: SQLite pro historii konverzací (rolling summary + poslední N zpráv) a log úkolů. -->