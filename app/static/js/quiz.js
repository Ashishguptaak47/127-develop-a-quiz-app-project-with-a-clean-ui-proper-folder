document.addEventListener("DOMContentLoaded", () => {
  const urlParams = new URLSearchParams(window.location.search);
  const category = urlParams.get("category") || "All";
  const count = urlParams.get("count") || 5;

  let questions = [];
  let currentIndex = 0;
  const userAnswers = {};

  const quizBox = document.getElementById("quiz-box");
  const resultBox = document.getElementById("result-box");
  const questionText = document.getElementById("question-text");
  const optionsContainer = document.getElementById("options-container");
  const currentStep = document.getElementById("current-step");
  const totalStep = document.getElementById("total-step");
  const categoryBadge = document.getElementById("category-badge");
  const progressBar = document.getElementById("progress-bar");
  const nextBtn = document.getElementById("next-btn");

  // Fetch questions from API
  fetch(`/api/questions?category=${encodeURIComponent(category)}&count=${encodeURIComponent(count)}`)
    .then(res => res.json())
    .then(data => {
      if (!data || data.length === 0) {
        quizBox.innerHTML = "<p>No questions found for this selection.</p><a href='/' class='btn'>Back Home</a>";
        return;
      }
      questions = data;
      totalStep.textContent = questions.length;
      renderQuestion();
    })
    .catch(err => {
      quizBox.innerHTML = `<p>Error loading questions: ${err.message}</p>`;
    });

  function renderQuestion() {
    const q = questions[currentIndex];
    categoryBadge.textContent = q.category;
    currentStep.textContent = currentIndex + 1;
    questionText.textContent = q.question;
    optionsContainer.innerHTML = "";

    const progress = ((currentIndex) / questions.length) * 100;
    progressBar.style.width = `${progress}%`;

    const optionLetters = ["A", "B", "C", "D"];
    q.options.forEach((opt, idx) => {
      const optionEl = document.createElement("div");
      optionEl.className = "option-item";
      if (userAnswers[q.id] === idx) {
        optionEl.classList.add("selected");
      }

      optionEl.innerHTML = `<span class="option-idx">${optionLetters[idx]}</span> <span>${opt}</span>`;
      optionEl.addEventListener("click", () => {
        userAnswers[q.id] = idx;
        document.querySelectorAll(".option-item").forEach(el => el.classList.remove("selected"));
        optionEl.classList.add("selected");
        nextBtn.removeAttribute("disabled");
      });
      optionsContainer.appendChild(optionEl);
    });

    nextBtn.disabled = userAnswers[q.id] === undefined;
    nextBtn.textContent = (currentIndex === questions.length - 1) ? "Finish Quiz" : "Next Question";
  }

  nextBtn.addEventListener("click", () => {
    if (currentIndex < questions.length - 1) {
      currentIndex++;
      renderQuestion();
    } else {
      submitQuiz();
    }
  });

  function submitQuiz() {
    quizBox.style.display = "none";
    resultBox.style.display = "block";
    resultBox.innerHTML = "<p style='text-align:center;'>Grading answers...</p>";

    fetch("/api/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ answers: userAnswers })
    })
      .then(res => res.json())
      .then(result => {
        renderResults(result);
      })
      .catch(err => {
        resultBox.innerHTML = `<p>Error grading quiz: ${err.message}</p>`;
      });
  }

  function renderResults(result) {
    let breakdownHtml = result.breakdown.map((item, idx) => `
      <div class="breakdown-card ${item.is_correct ? 'correct' : 'incorrect'}">
        <p><strong>#${idx + 1}: ${item.question}</strong></p>
        <p style="font-size:0.9rem; margin-top: 0.3rem;">
          Your Answer: <span style="color: ${item.is_correct ? 'var(--success)' : 'var(--error)'}">${item.selected_text}</span>
          ${!item.is_correct ? `<br>Correct Answer: <strong>${item.correct_text}</strong>` : ''}
        </p>
        <p class="explanation-text">${item.explanation}</p>
      </div>
    `).join("");

    resultBox.innerHTML = `
      <div class="result-header">
        <h2>Quiz Completed!</h2>
        <div class="score-circle">${result.score_percentage}%</div>
        <p class="subtitle">You scored ${result.correct} out of ${result.total}</p>
      </div>
      <div class="breakdown-list">
        ${breakdownHtml}
      </div>
      <div style="margin-top: 1.5rem;">
        <a href="/" class="btn">Take Another Quiz</a>
      </div>
    `;
  }
});
