document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("uploadForm");
  const resultDiv = document.getElementById("result");
  const generateBtn = document.getElementById("generateBtn");

  let uploadedResume = null;
  let uploadedJD = null;

  document.getElementById("resume").addEventListener("change", (e) => {
    uploadedResume = e.target.files[0];
  });

  document.getElementById("jobdesc").addEventListener("change", (e) => {
    uploadedJD = e.target.files[0];
  });

  // Compare & Analyze
  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    if (!uploadedResume || !uploadedJD) {
      resultDiv.innerText = "⚠️ Please upload both resume and job description.";
      return;
    }

    const formData = new FormData();
    formData.append("resume", uploadedResume);
    formData.append("jobdesc", uploadedJD);

    resultDiv.innerText = "🔍 Analyzing, please wait...";

    try {
      const response = await fetch("http://127.0.0.1:5000/compare", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      console.log("🔁 Server Response:", data);

      if (data.message) {
        resultDiv.innerHTML = `<pre>${data.message}</pre>`;
      } else {
        resultDiv.innerText = "⚠️ No message from backend.";
      }

    } catch (err) {
      resultDiv.innerText = "❌ Error talking to backend.";
      console.error("Compare Error:", err);
    }
  });

  // Generate Questions
  generateBtn?.addEventListener("click", async () => {
    if (!uploadedResume || !uploadedJD) {
      resultDiv.innerText = "⚠️ Please upload both resume and job description.";
      return;
    }

    const formData = new FormData();
    formData.append("resume", uploadedResume);
    formData.append("jobdesc", uploadedJD);

    resultDiv.innerText = "🤖 Generating questions...";

    try {
      const response = await fetch("http://127.0.0.1:5000/generate_questions", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      console.log("🧠 Question Response:", data);

      if (data.questions) {
        resultDiv.innerHTML = `<pre>${data.questions}</pre>`;
      } else {
        resultDiv.innerText = "⚠️ No questions from backend.";
      }

    } catch (err) {
      resultDiv.innerText = "❌ Failed to generate questions.";
      console.error("Generate Error:", err);
    }
  });
});
