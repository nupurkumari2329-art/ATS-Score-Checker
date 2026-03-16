const express = require("express");
const cors = require("cors");
const bodyParser = require("body-parser");

const app = express();
app.use(cors());
app.use(bodyParser.json());

// Simple ATS Score Endpoint
app.post("/ats", (req, res) => {
  const { resumeText, jobDescription } = req.body;

  if (!resumeText || !jobDescription) {
    return res.status(400).json({ error: "Missing required fields" });
  }

  const resumeWords = resumeText.toLowerCase().split(" ");
  const jdWords = jobDescription.toLowerCase().split(" ");
  
  let matchCount = 0;
  jdWords.forEach(word => {
    if (resumeWords.includes(word)) matchCount++;
  });

  const score = Math.round((matchCount / jdWords.length) * 100);

  res.json({
    atsScore: score,
    matchedWords: matchCount,
    totalWords: jdWords.length
  });
});

app.listen(3000, () => {
  console.log("ATS service running on port 3000");
})