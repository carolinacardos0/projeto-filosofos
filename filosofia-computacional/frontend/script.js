// Configuração e dados
const philosophicalTerms = [
    "filosofia", "filosófico", "filosófica", "ética", "moral", "existência",
    "essência", "razão", "lógica", "metafísica", "epistemologia", "ontologia",
    "dialética", "fenomenologia", "existencialismo", "estoicismo", "racionalismo",
    "empirismo", "idealismo", "materialismo", "liberdade", "consciência", "realidade",
    "verdade", "conhecimento", "mente", "corpo", "deus", "alma", "valor", "cultura"
];

const schools = {
    "estoicismo": {
        "style": "lógico",
        "key_concepts": ["virtude", "razão", "autocontrole", "natureza", "destino"],
        "tone": "sereno",
        "representatives": ["Sêneca", "Marco Aurélio", "Epicteto"],
        "political_leaning": "centro",
        "epistemology": "racionalista"
    },
    "existencialismo": {
        "style": "dialético",
        "key_concepts": ["liberdade", "existência", "angústia", "autenticidade", "nada"],
        "tone": "passional",
        "representatives": ["Sartre", "Camus", "Kierkegaard", "Nietzsche"],
        "political_leaning": "esquerda",
        "epistemology": "fenomenológica"
    },
    "idealismo": {
        "style": "racional",
        "key_concepts": ["ideia", "espírito", "razão", "absoluto", "dialética"],
        "tone": "sistemático",
        "representatives": ["Hegel", "Platão", "Kant", "Fichte"],
        "political_leaning": "centro-direita",
        "epistemology": "idealista"
    },
    "materialismo": {
        "style": "empírico",
        "key_concepts": ["matéria", "experiência", "ciência", "realidade", "dialética"],
        "tone": "crítico",
        "representatives": ["Marx", "Engels", "Demócrito", "Epicuro"],
        "political_leaning": "esquerda",
        "epistemology": "materialista"
    }
};

const knowledgeBase = {
    "historical_events": {
        "revolução_francesa": "1789-1799: Queda da monarquia, ascensão dos ideais iluministas",
        "revolução_industrial": "Século XVIII-XIX: Transformação tecnológica e social",
        "guerras_mundiais": "1914-1918 e 1939-1945: Conflitos globais que moldaram o século XX"
    },
    "political_concepts": {
        "democracia": "Governo do povo, para o povo",
        "socialismo": "Propriedade coletiva dos meios de produção",
        "capitalismo": "Economia baseada na propriedade privada e mercado",
        "liberalismo": "Primazia da liberdade individual"
    },
    "philosophical_concepts": {
        "epistemologia": "Teoria do conhecimento",
        "ontologia": "Estudo do ser",
        "ética": "Estudo dos valores morales",
        "estética": "Estudo da beleza e arte"
    }
};

// Funções utilitárias
function randomChoice(array) {
    return array[Math.floor(Math.random() * array.length)];
}

function openTab(tabId) {
    document.querySelectorAll('.tab-content').forEach(tab => tab.classList.remove('active'));
    document.getElementById(tabId).classList.add('active');
    document.querySelectorAll('.tab-button').forEach(button => button.classList.remove('active'));
    event.currentTarget.classList.add('active');
}

// Análise de texto
function analyzeText() {
    const text = document.getElementById('text-input').value;
    if (!text.trim()) {
        alert('Por favor, insira um texto para análise.');
        return;
    }

    const words = text.toLowerCase().split(/\s+/);
    const wordCount = words.length;
    
    const wordFreq = {};
    words.forEach(word => {
        if (word.length > 3) {
            wordFreq[word] = (wordFreq[word] || 0) + 1;
        }
    });
    
    const sortedWords = Object.entries(wordFreq)
        .sort((a, b) => b[1] - a[1])
        .slice(0, 15);
    
    const foundConcepts = philosophicalTerms.filter(term => text.toLowerCase().includes(term));
    
    const resultsDiv = document.getElementById('results-content');
    resultsDiv.innerHTML = `
        <div class="argument">
            <h4>📊 Estatísticas do Texto</h4>
            <p>Total de palavras: <strong>${wordCount}</strong></p>
            <p>Conceitos filosóficos encontrados: <strong>${foundConcepts.length}</strong></p>
        </div>
        
        <div class="argument">
            <h4>🎯 Conceitos Identificados</h4>
            <ul>
                ${foundConcepts.map(concept => `<li>${concept}</li>`).join('')}
            </ul>
        </div>
        
        <div class="argument">
            <h4>📈 Palavras Mais Frequentes</h4>
            <ul>
                ${sortedWords.map(([word, count]) => `<li>${word}: ${count} ocorrências</li>`).join('')}
            </ul>
        </div>
    `;
    
    document.getElementById('text-results').classList.remove('hidden');
}

// Ontologia
function generateOntology() {
    const graphDiv = document.getElementById('ontology-graph');
    graphDiv.innerHTML = '<svg width="100%" height="100%" id="ontology-svg"></svg>';
    
    const nodes = [
        { id: "filosofia", label: "filosofia", size: 20, x: 400, y: 200 },
        { id: "ética", label: "ética", size: 15, x: 300, y: 300 },
        { id: "existência", label: "existência", size: 12, x: 500, y: 300 },
        { id: "razão", label: "razão", size: 18, x: 250, y: 150 },
        { id: "liberdade", label: "liberdade", size: 16, x: 550, y: 150 },
        { id: "verdade", label: "verdade", size: 14, x: 350, y: 400 }
    ];
    
    const links = [
        { source: "filosofia", target: "ética", type: "related" },
        { source: "filosofia", target: "existência", type: "related" },
        { source: "filosofia", target: "razão", type: "related" },
        { source: "ética", target: "liberdade", type: "related" },
        { source: "existência", target: "liberdade", type: "related" },
        { source: "razão", target: "verdade", type: "related" }
    ];
    
    const svg = d3.select("#ontology-svg");
    const width = graphDiv.clientWidth;
    const height = graphDiv.clientHeight;
    
    // Desenhar links
    svg.selectAll("line")
        .data(links)
        .enter()
        .append("line")
        .attr("x1", d => nodes.find(n => n.id === d.source).x)
        .attr("y1", d => nodes.find(n => n.id === d.source).y)
        .attr("x2", d => nodes.find(n => n.id === d.target).x)
        .attr("y2", d => nodes.find(n => n.id === d.target).y)
        .attr("stroke", "#999")
        .attr("stroke-width", 2);
    
    // Desenhar nós
    svg.selectAll("circle")
        .data(nodes)
        .enter()
        .append("circle")
        .attr("cx", d => d.x)
        .attr("cy", d => d.y)
        .attr("r", d => d.size)
        .attr("fill", "#2563eb")
        .attr("stroke", "#fff")
        .attr("stroke-width", 2);
    
    // Adicionar labels
    svg.selectAll("text")
        .data(nodes)
        .enter()
        .append("text")
        .attr("x", d => d.x)
        .attr("y", d => d.y + 5)
        .attr("text-anchor", "middle")
        .attr("fill", "white")
        .attr("font-size", "12px")
        .text(d => d.label);
}

// Sistema de debate
function simulateDebate() {
    const topic = document.getElementById('debate-topic').value;
    if (!topic) {
        alert('Por favor, informe um tópico para o debate.');
        return;
    }
    
    const selectedSchools = Array.from(document.querySelectorAll('input[name="school"]:checked'))
        .map(checkbox => checkbox.value);
    
    if (selectedSchools.length < 1) {
        alert('Selecione pelo menos uma escola filosófica para o debate.');
        return;
    }
    
    const debate = {
        topic: topic,
        participants: selectedSchools,
        rounds: []
    };
    
    // Gerar 3 rodadas de debate
    for (let roundNum = 0; roundNum < 3; roundNum++) {
        const roundData = {
            round: roundNum + 1,
            arguments: []
        };
        
        for (const school of selectedSchools) {
            const argument = generateArgument(school, topic, roundNum);
            roundData.arguments.push({
                school: school,
                argument: argument
            });
        }
        
        debate.rounds.push(roundData);
    }
    
    debate.synthesis = "Este debate demonstra as diversas perspectivas sobre o tema, destacando a complexidade e multidimensionalidade da questão filosófica em discussão. Cada escola contribui com insights valiosos, revelando diferentes facetas do problema.";
    
    displayDebateResults(debate);
}

function generateArgument(school, topic, roundNum) {
    const profile = schools[school];
    
    const argumentTypes = [
        () => generateHistoricalArgument(profile, topic),
        () => generatePhilosophicalArgument(profile, topic),
        () => generatePoliticalArgument(profile, topic)
    ];
    
    const argument = randomChoice(argumentTypes)();
    
    // Adicionar elementos retóricos baseados no estilo
    let enhancedArgument = argument;
    if (profile.style === "lógico") {
        enhancedArgument = "Logicamente, " + argument;
    } else if (profile.style === "dialético") {
        enhancedArgument = "Dialeticamente, " + argument;
    } else if (profile.style === "empírico") {
        enhancedArgument = "Empiricamente, " + argument;
    }
    
    return enhancedArgument;
}

function generateHistoricalArgument(profile, topic) {
    const historicalExamples = Object.keys(knowledgeBase.historical_events);
    const example = randomChoice(historicalExamples);
    
    const templates = [
        `Como demonstrado ${example}, ${topic} sempre foi fundamental porque ${knowledgeBase.historical_events[example]}.`,
        `A lição histórica do ${example} nos ensina que ${topic} deve ser entendido através de ${randomChoice(profile.key_concepts)}.`,
        `${randomChoice(profile.representatives)} analisou ${example} para mostrar que ${topic} é crucial para ${randomChoice(profile.key_concepts)}.`
    ];
    
    return randomChoice(templates);
}

function generatePhilosophicalArgument(profile, topic) {
    const philosophicalTerms = Object.keys(knowledgeBase.philosophical_concepts);
    const term = randomChoice(philosophicalTerms);
    const representative = randomChoice(profile.representatives);
    
    const templates = [
        `Do ponto de vista ${profile.epistemology}, ${topic} relaciona-se com ${knowledgeBase.philosophical_concepts[term]}.`,
        `${representative} argumentaria que ${topic} é uma manifestação de ${randomChoice(profile.key_concepts)}.`,
        `A perspectiva ${school} demonstra que ${topic} deve ser compreendido através do conceito de ${randomChoice(profile.key_concepts)}.`
    ];
    
    return randomChoice(templates);
}

function generatePoliticalArgument(profile, topic) {
    const politicalTerms = Object.keys(knowledgeBase.political_concepts);
    const term = randomChoice(politicalTerms);
    
    const templates = [
        `Politicamente, ${topic} está intrinsecamente ligado ao ${term} porque ${knowledgeBase.political_concepts[term]}.`,
        `Como escola de orientação ${profile.political_leaning}, defendemos que ${topic} deve ser abordado através do ${term}.`,
        `A relação entre ${topic} e ${term} é evidente quando consideramos ${randomChoice(profile.key_concepts)}.`
    ];
    
    return randomChoice(templates);
}

function displayDebateResults(debate) {
    const debateContent = document.getElementById('debate-content');
    let html = `<div class="argument"><h4>🎯 Tópico: ${debate.topic}</h4></div>`;
    
    debate.rounds.forEach(round => {
        html += `<div class="argument"><h4>🔄 Rodada ${round.round}:</h4></div>`;
        
        round.arguments.forEach(arg => {
            html += `
                <div class="argument">
                    <h4>${arg.school.toUpperCase()}:</h4>
                    <p>${arg.argument}</p>
                </div>
            `;
        });
    });
    
    html += `<div class="argument">
                <h4>📝 Síntese:</h4>
                <p>${debate.synthesis}</p>
            </div>`;
    
    debateContent.innerHTML = html;
    document.getElementById('debate-results').classList.remove('hidden');
}

// Detector de imparcialidade
function analyzeImpartiality() {
    let text = document.getElementById('impartiality-text').value;
    
    // Se não tem texto direto, verificar se tem arquivo
    if (!text.trim()) {
        const fileInput = document.getElementById('impartiality-file');
        if (fileInput.files.length > 0) {
            const file = fileInput.files[0];
            const reader = new FileReader();
            reader.onload = function(e) {
                text = e.target.result;
                performImpartialityAnalysis(text);
            };
            reader.readAsText(file);
            return;
        } else {
            alert('Por favor, insira um texto ou selecione um arquivo para análise.');
            return;
        }
    }
    
    performImpartialityAnalysis(text);
}

function performImpartialityAnalysis(text) {
    // Análise simples de viés (implementação simplificada)
    const politicalIndicators = {
        "esquerda": ["socialismo", "comunismo", "revolução", "proletariado", "igualdade", "coletivo"],
        "direita": ["capitalismo", "liberalismo", "mercado", "propriedade", "indivíduo", "tradição"],
        "centro": ["democracia", "diálogo", "consenso", "moderação", "equilíbrio", "reforma"]
    };
    
    const textLower = text.toLowerCase();
    const biasResults = {};
    
    for (const [bias, terms] of Object.entries(politicalIndicators)) {
        biasResults[bias] = terms.filter(term => textLower.includes(term)).length;
    }
    
    const total = Object.values(biasResults).reduce((sum, count) => sum + count, 0);
    let impartialityScore = 50; // Score base
    
    if (total > 0) {
        // Calcular scores percentuais
        for (const bias in biasResults) {
            biasResults[bias] = (biasResults[bias] / total) * 100;
        }
        
        // Quanto mais balanceado, maior a imparcialidade
        const values = Object.values(biasResults);
        const maxBias = Math.max(...values);
        impartialityScore = 100 - (maxBias / 100 * 50);
    }
    
    // Gerar recomendação
    let recommendation = "Texto relativamente balanceado.";
    if (impartialityScore < 40) {
        const dominantBias = Object.entries(biasResults).reduce((a, b) => a[1] > b[1] ? a : b)[0];
        recommendation = `Forte viés ${dominantBias}. Considere incluir mais perspectivas ${dominantBias === 'esquerda' ? 'de direita' : 'de esquerda'}.`;
    } else if (impartialityScore > 80) {
        recommendation = "Excelente equilíbrio de perspectivas!";
    }
    
    displayImpartialityResults(impartialityScore, biasResults, recommendation);
}

function displayImpartialityResults(score, biasResults, recommendation) {
    const contentDiv = document.getElementById('impartiality-content');
    
    contentDiv.innerHTML = `
        <div class="argument">
            <h4>📊 Score de Imparcialidade: ${score.toFixed(1)}%</h4>
            <div class="progress-bar">
                <div class="progress-fill" style="width: ${score}%"></div>
            </div>
        </div>
        
        <div class="argument">
            <h4>🧭 Distribuição de Viés Político</h4>
            ${Object.entries(biasResults).map(([bias, percent]) => `
                <p>${bias}: ${percent.toFixed(1)}%</p>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${percent}%"></div>
                </div>
            `).join('')}
        </div>
        
        <div class="argument">
            <h4>💡 Recomendação</h4>
            <p>${recommendation}</p>
        </div>
        
        <div class="argument">
            <h4>📋 Métricas Detalhadas</h4>
            <p>• Análise baseada em terminologia política</p>
            <p>• Considera balanceamento entre perspectivas</p>
            <p>• Score de 0-100% (maior = mais imparcial)</p>
        </div>
    `;
    
    document.getElementById('impartiality-results').classList.remove('hidden');
}

// Sistema de upload
document.addEventListener('DOMContentLoaded', function() {
    setupDragAndDrop();
    document.getElementById('file-input').addEventListener('change', handleFileSelect);
    document.getElementById('impartiality-file').addEventListener('change', handleImpartialityFileSelect);
});

function setupDragAndDrop() {
    const dropZone = document.getElementById('drop-zone');
    
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, highlight, false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, unhighlight, false);
    });

    function highlight() {
        dropZone.style.borderColor = '#3b82f6';
        dropZone.style.transform = 'scale(1.02)';
    }

    function unhighlight() {
        dropZone.style.borderColor = '#2563eb';
        dropZone.style.transform = 'scale(1)';
    }

    dropZone.addEventListener('drop', handleDrop, false);

    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    }
}

function handleFileSelect(e) {
    handleFiles(e.target.files);
}

function handleImpartialityFileSelect(e) {
    if (e.target.files.length > 0) {
        const file = e.target.files[0];
        const reader = new FileReader();
        reader.onload = function(e) {
            document.getElementById('impartiality-text').value = e.target.result;
        };
        reader.readAsText(file);
    }
}

function handleFiles(files) {
    const fileList = document.getElementById('file-list');
    if (!fileList) return;
    
    fileList.innerHTML = '';
    
    Array.from(files).forEach(file => {
        if (file.type.startsWith('text/') || file.name.endsWith('.txt')) {
            const fileDiv = document.createElement('div');
            fileDiv.className = 'argument';
            fileDiv.innerHTML = `
                <h4>${file.name}</h4>
                <p>Tipo: ${file.type} | Tamanho: ${(file.size / 1024).toFixed(2)} KB</p>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: 0%"></div>
                </div>
            `;
            fileList.appendChild(fileDiv);
            
            simulateUpload(fileDiv, file);
        }
    });
}

function simulateUpload(fileDiv, file) {
    const progressBar = fileDiv.querySelector('.progress-fill');
    let progress = 0;
    
    const interval = setInterval(() => {
        progress += Math.random() * 15;
        if (progress >= 100) {
            progress = 100;
            clearInterval(interval);
            fileDiv.innerHTML += `<p style="color: #10b981; margin-top: 10px;">✓ Upload concluído</p>`;
            
            // Ler arquivo e colocar na textarea
            const reader = new FileReader();
            reader.onload = function(e) {
                document.getElementById('text-input').value = e.target.result;
            };
            reader.readAsText(file);
        }
        progressBar.style.width = progress + '%';
    }, 200);
}

// Inicializar ontologia quando a aba for clicada
document.getElementById('ontology-tab').addEventListener('click', function() {
    setTimeout(generateOntology, 100);
});