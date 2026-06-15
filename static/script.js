document.addEventListener("DOMContentLoaded", () => {
    
    /* ==========================================================================
       TAB NAVIGATION
       ========================================================================== */
    const tabBtns = document.querySelectorAll(".tab-btn");
    const tabPanels = document.querySelectorAll(".tab-panel");

    tabBtns.forEach(btn => {
        btn.addEventListener("click", () => {
            const tabId = btn.getAttribute("data-tab");

            // Deactivate all buttons and panels
            tabBtns.forEach(b => b.classList.remove("active"));
            tabPanels.forEach(p => p.classList.remove("active"));

            // Activate select button and panel
            btn.classList.add("active");
            document.getElementById(tabId).classList.add("active");
        });
    });

    /* ==========================================================================
       PASSWORD ANALYZER DOM ELEMENTS
       ========================================================================== */
    const passwordInput = document.getElementById("password-input");
    const togglePasswordBtn = document.getElementById("toggle-password");
    const analyzeBtn = document.getElementById("analyze-btn");
    const clearBtn = document.getElementById("clear-btn");
    
    const strengthProgress = document.getElementById("strength-progress");
    const meterScorePercent = document.getElementById("meter-score-percent");
    const ratingText = document.getElementById("rating-text");
    
    const scoreVal = document.getElementById("score-val");
    const ratingBadge = document.getElementById("rating-badge");
    const entropyVal = document.getElementById("entropy-val");
    const entropyLevel = document.getElementById("entropy-level");
    

    
    const suggestionsList = document.getElementById("suggestions-list");

    // Checklist Elements
    const chkLen = document.getElementById("chk-len");
    const chkUpper = document.getElementById("chk-upper");
    const chkLower = document.getElementById("chk-lower");
    const chkDigit = document.getElementById("chk-digit");
    const chkSymbol = document.getElementById("chk-symbol");
    const chkCommon = document.getElementById("chk-common");
    const chkRep = document.getElementById("chk-rep");
    const chkSeqNum = document.getElementById("chk-seq-num");
    const chkSeqLet = document.getElementById("chk-seq-let");
    const chkKbd = document.getElementById("chk-kbd");

    /* ==========================================================================
       PASSWORD GENERATOR DOM ELEMENTS
       ========================================================================== */
    const genLengthSlider = document.getElementById("gen-length");
    const lengthValDisplay = document.getElementById("length-val");
    const genUpperChk = document.getElementById("gen-upper");
    const genLowerChk = document.getElementById("gen-lower");
    const genNumbersChk = document.getElementById("gen-numbers");
    const genSymbolsChk = document.getElementById("gen-symbols");
    const generateBtn = document.getElementById("generate-btn");
    const generatedDisplay = document.getElementById("generated-password-display");
    const copyBtn = document.getElementById("copy-btn");

    /* ==========================================================================
       ANALYZER INTERACTIVE LOGIC
       ========================================================================== */
    // Toggle password text visibility
    togglePasswordBtn.addEventListener("click", () => {
        const type = passwordInput.getAttribute("type") === "password" ? "text" : "password";
        passwordInput.setAttribute("type", type);
        
        // Toggle Icon
        const icon = togglePasswordBtn.querySelector("i");
        if (type === "text") {
            icon.classList.remove("fa-regular", "fa-eye");
            icon.classList.add("fa-solid", "fa-eye-slash");
        } else {
            icon.classList.remove("fa-solid", "fa-eye-slash");
            icon.classList.add("fa-regular", "fa-eye");
        }
    });

    // Clear password input
    clearBtn.addEventListener("click", () => {
        passwordInput.value = "";
        resetAnalyzerUI();
    });

    // Reset UI to default empty states
    function resetAnalyzerUI() {
        strengthProgress.style.width = "0%";
        strengthProgress.style.backgroundColor = "var(--danger)";
        meterScorePercent.textContent = "0%";
        ratingText.textContent = "None";
        ratingText.className = "";
        
        scoreVal.innerHTML = '0<span class="max-val">/10</span>';
        ratingBadge.textContent = "Very Weak";
        ratingBadge.className = "metric-label badge-danger";
        
        entropyVal.innerHTML = '0 <span class="unit-val">bits</span>';
        entropyLevel.textContent = "Low";
        entropyLevel.className = "metric-label";
        

        
        suggestionsList.innerHTML = '<li class="empty-state">Enter a password to begin analysis.</li>';

        // Reset checkmarks to red crosses (for rules) or green checks (for pattern safeguards)
        const rules = [chkLen, chkUpper, chkLower, chkDigit, chkSymbol];
        rules.forEach(el => {
            el.innerHTML = '<i class="fa-solid fa-xmark text-danger"></i> ' + el.textContent.split(' ').slice(1).join(' ');
        });

        const safeguards = [chkCommon, chkRep, chkSeqNum, chkSeqLet, chkKbd];
        safeguards.forEach(el => {
            el.innerHTML = '<i class="fa-solid fa-circle-check text-green"></i> ' + el.textContent.split(' ').slice(1).join(' ');
        });
    }

    // Call API and analyze
    async function performAnalysis() {
        const password = passwordInput.value;
        if (!password) {
            resetAnalyzerUI();
            return;
        }

        try {
            const response = await fetch("/analyze", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ password: password })
            });

            if (!response.ok) {
                throw new Error("Network response was not ok");
            }

            const data = await response.json();
            updateAnalyzerUI(data);

        } catch (error) {
            console.error("Error analyzing password:", error);
        }
    }

    // Update frontend components with backend results
    function updateAnalyzerUI(data) {
        const score = data.score;
        const strength = data.strength;
        const percentage = score * 10; // score out of 10

        // 1. Update Meter Progress Bar
        strengthProgress.style.width = `${percentage}%`;
        meterScorePercent.textContent = `${percentage}%`;
        ratingText.textContent = strength;

        // Set colors based on strength level
        let themeColor = "var(--danger)";
        let badgeClass = "badge-danger";
        
        if (strength === "Weak") {
            themeColor = "#ff5722";
            badgeClass = "badge-danger";
            ratingText.className = "text-danger";
        } else if (strength === "Medium") {
            themeColor = "var(--amber)";
            badgeClass = "badge-warning";
            ratingText.className = "text-amber";
        } else if (strength === "Strong") {
            themeColor = "#8bc34a";
            badgeClass = "badge-success";
            ratingText.className = "text-green";
        } else if (strength === "Very Strong") {
            themeColor = "var(--green)";
            badgeClass = "badge-cyan";
            ratingText.className = "text-cyan";
        } else {
            ratingText.className = "text-danger";
        }
        
        strengthProgress.style.backgroundColor = themeColor;

        // 2. Score Badge
        scoreVal.innerHTML = `${score}<span class="max-val">/10</span>`;
        ratingBadge.textContent = strength;
        ratingBadge.className = `metric-label ${badgeClass}`;

        // 3. Entropy Badge
        entropyVal.innerHTML = `${data.entropy} <span class="unit-val">bits</span>`;
        entropyLevel.textContent = data.entropy_level;
        
        let entropyBadgeClass = "badge-danger";
        if (data.entropy_level === "Medium") entropyBadgeClass = "badge-warning";
        if (data.entropy_level === "High") entropyBadgeClass = "badge-success";
        entropyLevel.className = `metric-label ${entropyBadgeClass}`;



        // 5. Checklist Updates
        updateCheckItem(chkLen, data.checks.length);
        updateCheckItem(chkUpper, data.checks.uppercase);
        updateCheckItem(chkLower, data.checks.lowercase);
        updateCheckItem(chkDigit, data.checks.numbers);
        updateCheckItem(chkSymbol, data.checks.symbols);
        
        // Safeguards: Pass means common_password is FALSE, vulnerabilities are FALSE
        updateCheckItem(chkCommon, !data.checks.common_password);
        updateCheckItem(chkRep, !data.pattern_vulnerabilities.repeated_characters);
        updateCheckItem(chkSeqNum, !data.pattern_vulnerabilities.sequential_numbers);
        updateCheckItem(chkSeqLet, !data.pattern_vulnerabilities.sequential_letters);
        updateCheckItem(chkKbd, !data.pattern_vulnerabilities.keyboard_patterns);

        // 6. Suggestions
        suggestionsList.innerHTML = "";
        if (data.suggestions.length === 0) {
            suggestionsList.innerHTML = '<li><i class="fa-solid fa-circle-check text-green"></i> No weaknesses detected! Great password.</li>';
        } else {
            data.suggestions.forEach(tip => {
                const li = document.createElement("li");
                li.textContent = tip;
                suggestionsList.appendChild(li);
            });
        }
    }

    // Toggle checkmark status in HTML
    function updateCheckItem(element, isPassed) {
        const text = element.textContent.trim().replace(/^✔|^✘|Min|Uppercase|Lowercase|Numerical|Special|No/, '').trim();
        const originalText = element.textContent.split(' ').slice(1).join(' ');
        
        if (isPassed) {
            element.innerHTML = `<i class="fa-solid fa-circle-check text-green"></i> ${originalText}`;
        } else {
            element.innerHTML = `<i class="fa-solid fa-xmark text-danger"></i> ${originalText}`;
        }
    }

    // Debounce function to prevent constant requests while typing
    let debounceTimer;
    passwordInput.addEventListener("input", () => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {
            performAnalysis();
        }, 250);
    });

    analyzeBtn.addEventListener("click", performAnalysis);


    /* ==========================================================================
       SECURE PASSWORD GENERATOR INTERACTIVE LOGIC
       ========================================================================== */
    // Sync slider value
    genLengthSlider.addEventListener("input", (e) => {
        lengthValDisplay.textContent = e.target.value;
    });

    // Generate action
    generateBtn.addEventListener("click", async () => {
        const length = parseInt(genLengthSlider.value);
        const uppercase = genUpperChk.checked;
        const lowercase = genLowerChk.checked;
        const numbers = genNumbersChk.checked;
        const symbols = genSymbolsChk.checked;

        // Ensure at least one check is active
        if (!uppercase && !lowercase && !numbers && !symbols) {
            generatedDisplay.textContent = "Select at least 1 option";
            generatedDisplay.style.color = "var(--danger)";
            return;
        }

        generatedDisplay.style.color = "var(--cyan)";
        generatedDisplay.textContent = "Generating...";

        try {
            const response = await fetch("/generate", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    length: length,
                    uppercase: uppercase,
                    lowercase: lowercase,
                    numbers: numbers,
                    symbols: symbols
                })
            });

            if (!response.ok) throw new Error("Generation call failed");
            
            const data = await response.json();
            
            // Interactive visual scramble effect
            animatePasswordReveal(data.password);

        } catch (error) {
            console.error("Generator error:", error);
            generatedDisplay.textContent = "Error Generating";
        }
    });

    // Password generation scrambled text visual effect
    function animatePasswordReveal(password) {
        const iterations = 4;
        let currentIter = 0;
        const intervalTime = 40; // ms
        
        const timer = setInterval(() => {
            if (currentIter >= iterations) {
                clearInterval(timer);
                generatedDisplay.textContent = password;
                return;
            }
            
            // Show random scrambled text
            let scrambled = "";
            const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*";
            for (let i = 0; i < password.length; i++) {
                scrambled += chars.charAt(Math.floor(Math.random() * chars.length));
            }
            generatedDisplay.textContent = scrambled;
            currentIter++;
        }, intervalTime);
    }

    // Copy to clipboard action
    copyBtn.addEventListener("click", () => {
        const textToCopy = generatedDisplay.textContent;
        if (textToCopy === "Click Generate" || textToCopy === "Generating..." || textToCopy === "Select at least 1 option" || textToCopy === "Error Generating") {
            return;
        }

        navigator.clipboard.writeText(textToCopy).then(() => {
            copyBtn.classList.add("copied");
            const icon = copyBtn.querySelector("i");
            icon.className = "fa-solid fa-check";
            
            setTimeout(() => {
                copyBtn.classList.remove("copied");
                icon.className = "fa-regular fa-copy";
            }, 1500);
        }).catch(err => {
            console.error("Failed to copy text: ", err);
        });
    });

    // Auto-initialize UI on load
    resetAnalyzerUI();
});
