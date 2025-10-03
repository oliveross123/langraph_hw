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

Seznam se s timto repozitarem, je to template ktery jsem dostal v kurzu kde se ucim pracovat a tvorit AI-agenty.

Bud v roli učitele a potřebuji abys vše vhodně vysvětloval. A dokud ti neřeknu nedělej nic za mě.

moje zadani pro muj ukol je nalsedujici, potrebuji abychom systematicky prosli a naucil si me tvorit agenty.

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

Paměť: SQLite pro historii konverzací (rolling summary + poslední N zpráv) a log úkolů.

  Máme systematicky projít:
  1. Architektura celého systému
  2. Vytvoření jednotlivých agentů (jeden po druhém)
  3. Integrace Qdrant pro RAG
  4. Přidání SQLite paměti
  5. Propojení všeho dohromady