import { useState } from "react";
import {
  doc,
  getDoc
} from "firebase/firestore";

import {
  useParams
} from "react-router-dom";

import {
  useEffect
} from "react";

import { db } from "../firebase";
import {
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  Radar,
  ResponsiveContainer,
} from "recharts";

function App() {
  const [resume, setResume] = useState(null);
  const [github, setGithub] = useState("");
  const [leetcode, setLeetcode] = useState("");
  const [testScore, setTestScore] = useState("");
  const [codechef, setCodechef] =
  useState("");
  const [instagram, setInstagram] =
  useState("");
  const [scholar, setScholar] =
  useState("");
  const [linkedin, setLinkedin] =
  useState("");
  const [hackerrank, setHackerRank] =
  useState("");
 const [gfg, setGfg] = useState("");
  const [jobRole, setJobRole] = useState("");
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(false);
const { driveId } = useParams();

const [drive, setDrive] =
  useState(null);
  const handleAnalyze = async () => {
    if (
  drive?.selectedFields?.includes(
    "resume"
  ) &&
  !resume
) {
  alert(
    "Upload Resume"
  );
  return;
}

    setLoading(true);

    const formData = new FormData();

if (
  drive?.selectedFields?.includes(
    "resume"
  )
) {
  formData.append(
    "resume",
    resume
  );
}
formData.append("job_role", jobRole);

if (
  drive?.selectedFields?.includes(
    "github"
  )
) {
  formData.append(
    "github_username",
    github
  );
}

if (
  drive?.selectedFields?.includes(
    "leetcode"
  )
) {
  formData.append(
    "leetcode_username",
    leetcode
  );
}

if (
  drive?.selectedFields?.includes(
    "codechef"
  )
) {
  formData.append(
    "codechef_username",
    codechef
  );
}

if (
  drive?.selectedFields?.includes(
    "gfg"
  )
) {
  formData.append(
    "gfg_username",
    gfg
  );
}

if (
  drive?.selectedFields?.includes(
    "testscore"
  )
) {
  formData.append(
    "test_score",
    testScore || 0
  );
}

    try {
      const response = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      setReport(data);
    } catch (error) {
      console.log(error);
      alert("Error analyzing candidate");
    }

    setLoading(false);
  };
  useEffect(() => {

  loadDrive();

}, []);

const loadDrive = async () => {

  const snap =
    await getDoc(
      doc(
        db,
        "recruitment_drives",
        driveId
      )
    );

  if (snap.exists()) {

    setDrive({
      id: snap.id,
      ...snap.data()
    });

    setJobRole(
      snap.data().jobRole
    );
  }
};

  const chartData = report
    ? [
        {
          subject: "Tech",
          value: report.dimensions.technical_depth,
        },
        {
          subject: "Problem Solving",
          value: report.dimensions.problem_solving,
        },
        {
          subject: "Projects",
          value: report.dimensions.project_maturity,
        },
        {
          subject: "Learning",
          value: report.dimensions.learning_activity,
        },
        {
          subject: "Presence",
          value: report.dimensions.engineering_presence,
        },
      ]
    : [];
   const resumeData =
  report?.analysis_results?.resume?.raw_data ?? {};

const githubData =
  report?.analysis_results?.github?.raw_data ?? {};

const leetcodeData =
  report?.analysis_results?.leetcode?.raw_data ?? {};

const codechefData =
  report?.analysis_results?.codechef?.raw_data ?? {};

const gfgData =
  report?.analysis_results?.gfg?.raw_data ?? {};

const testscoreData =
  report?.analysis_results?.testscore?.raw_data ?? {};
  

  return (
    <div className="min-h-screen bg-slate-900 text-white p-10">
      <h1 className="text-5xl font-bold mb-10">
        AI Candidate Analyzer
      </h1>

    <div className="bg-slate-800 p-6 rounded-xl mb-10">

  {drive && (
    <div className="mb-6 bg-slate-700 p-4 rounded-lg">

      <h2 className="text-2xl font-bold">
        {drive.jobRole}
      </h2>

      <p className="text-slate-300 mt-2">
        {drive.description}
      </p>

      <div className="flex gap-2 mt-4 flex-wrap">

        {drive.selectedFields?.map((field) => (

          <span
            key={field}
            className="bg-blue-600 px-3 py-1 rounded-full"
          >
            {field}
          </span>

        ))}

      </div>

    </div>
  )}

  {/* Resume */}

  {drive?.selectedFields?.includes("resume") && (

    <div className="mb-4">

      <input
        type="file"
        onChange={(e) =>
          setResume(
            e.target.files[0]
          )
        }
        className="w-full"
      />

    </div>

  )}

  {/* GitHub */}

  {drive?.selectedFields?.includes("github") && (

    <div className="mb-4">

      <input
        type="text"
        placeholder="GitHub Username"
        value={github}
        onChange={(e) =>
          setGithub(
            e.target.value
          )
        }
        className="w-full p-3 rounded bg-slate-700"
      />

    </div>

  )}

  {/* LeetCode */}

  {drive?.selectedFields?.includes("leetcode") && (

    <div className="mb-4">

      <input
        type="text"
        placeholder="LeetCode Username"
        value={leetcode}
        onChange={(e) =>
          setLeetcode(
            e.target.value
          )
        }
        className="w-full p-3 rounded bg-slate-700"
      />

    </div>

  )}

  {/* LinkedIn */}

  {drive?.selectedFields?.includes("linkedin") && (

    <div className="mb-4">

      <input
        type="text"
        placeholder="LinkedIn Profile URL"
        value={linkedin}
        onChange={(e) =>
          setLinkedin(
            e.target.value
          )
        }
        className="w-full p-3 rounded bg-slate-700"
      />

    </div>

  )}

  {/* Instagram */}

  {drive?.selectedFields?.includes("instagram") && (

    <div className="mb-4">

     <input
  type="text"
  placeholder="Instagram Username"
  value={instagram}
  onChange={(e) =>
    setInstagram(
      e.target.value
    )
  }
  className="w-full p-3 rounded bg-slate-700"
/>

    </div>

  )}
  {
  drive?.selectedFields?.includes(
    "gfg"
  ) && (

    <div className="mb-4">

      <input
        type="text"
        placeholder="GeeksForGeeks Username"
        value={gfg}
        onChange={(e) =>
          setGfg(
            e.target.value
          )
        }
        className="w-full p-3 rounded bg-slate-700"
      />

    </div>
  )
}

  {/* HackerRank */}

  {drive?.selectedFields?.includes("hackerrank") && (

    <div className="mb-4">

      <input
        type="text"
        placeholder="HackerRank Username"
        value={hackerrank}
        onChange={(e) =>
          setHackerRank(
            e.target.value
          )
        }
        className="w-full p-3 rounded bg-slate-700"
      />

    </div>

  )}

  {/* CodeChef */}

  {drive?.selectedFields?.includes("codechef") && (

  <div className="mb-4">

    <input
      type="text"
      placeholder="CodeChef Username"
      value={codechef}
      onChange={(e) =>
        setCodechef(
          e.target.value
        )
      }
      className="w-full p-3 rounded bg-slate-700"
    />

  </div>

)}

  {/* Test Score */}

  {drive?.selectedFields?.includes("testscore") && (

    <div className="mb-4">

      <input
        type="number"
        placeholder="Test Score (0-100)"
        value={testScore}
        onChange={(e) =>
          setTestScore(
            e.target.value
          )
        }
        className="w-full p-3 rounded bg-slate-700"
      />

    </div>

  )}

  {/* Google Scholar */}

  {drive?.selectedFields?.includes("googlescholar") && (

    <div className="mb-4">

      <input
  type="text"
  placeholder="Google Scholar Author Name"
  value={scholar}
  onChange={(e) =>
    setScholar(
      e.target.value
    )
  }
  className="w-full p-3 rounded bg-slate-700"
/>

    </div>

  )}

  <div className="mb-4">

    <input
      type="text"
      placeholder="Job Role"
      value={jobRole}
      onChange={(e) =>
        setJobRole(
          e.target.value
        )
      }
      className="w-full p-3 rounded bg-slate-700"
    />

  </div>

  <button
    onClick={handleAnalyze}
    className="bg-blue-600 hover:bg-blue-700 px-6 py-3 rounded-lg"
  >
    {loading
      ? "Analyzing..."
      : "Analyze Candidate"}
  </button>

</div>

      {report && (
        <div>
            
          {/* Candidate Overview */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-3xl font-bold mb-5">
              Candidate Overview
            </h2>

            <div className="grid md:grid-cols-3 gap-5">
              <div className="bg-slate-700 p-4 rounded-lg">
                <p className="text-gray-400 text-sm">Candidate Name</p>
                <p className="text-xl font-semibold mt-2">
                  {report.candidate_name || "Not Found"}
                </p>
              </div>

              <div className="bg-slate-700 p-4 rounded-lg">
                <p className="text-gray-400 text-sm">CGPA</p>
                <p className="text-xl font-semibold mt-2">
                  {report.cgpa || "N/A"}
                </p>
              </div>

              <div className="bg-slate-700 p-4 rounded-lg">
                <p className="text-gray-400 text-sm">Target Role</p>
                <p className="text-xl font-semibold mt-2">
                  {report.job_role}
                </p>
              </div>
            </div>
          </div>

          {/* Executive Summary */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-3xl font-bold mb-5">
              Executive Summary
            </h2>

            <p className="text-lg leading-8 text-slate-300 whitespace-pre-line border-l-4 border-blue-500 pl-4">
              {report.candidate_summary}
            </p>
          </div>

          {/* Hiring Manager Notes */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-3xl font-bold mb-5">
              Hiring Manager Notes
            </h2>

            <div className="space-y-3">
              {report.hiring_manager_notes?.map((note, index) => (
                <div
                  key={index}
                  className="bg-slate-700 p-4 rounded-lg"
                >
                  • {note}
                </div>
              ))}
            </div>
          </div>
          <div className="bg-slate-800 p-6 rounded-xl mb-10">

  <h2 className="text-3xl font-bold mb-5">
    Interview Focus Areas
  </h2>

  {report.interview_focus_areas?.map(
    (item, index) => (

      <div
        key={index}
        className="bg-slate-700 p-4 rounded-lg mb-3"
      >
        • {item}
      </div>

    )
  )}

</div>
<div className="bg-red-900 p-6 rounded-xl mb-10">

  <h2 className="text-3xl font-bold mb-5">
    Hiring Risks
  </h2>

  {report.hiring_risks?.map(
    (item, index) => (

      <div
        key={index}
        className="bg-red-800 p-4 rounded-lg mb-3"
      >
        • {item}
      </div>

    )
  )}

</div>

          {/* Radar Chart */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-3xl font-bold mb-5">
              Candidate Skill Radar
            </h2>

            <div className="w-full h-[400px]">
              <ResponsiveContainer width="100%" height="100%">
                <RadarChart data={chartData}>
                  <PolarGrid />
                  <PolarAngleAxis dataKey="subject" />
                  <PolarRadiusAxis angle={30} domain={[0, 100]} />
                  <Radar
                    name="Candidate"
                    dataKey="value"
                    stroke="#22c55e"
                    fill="#22c55e"
                    fillOpacity={0.5}
                  />
                </RadarChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* Dimension Cards */}
          <div className="grid grid-cols-2 md:grid-cols-6 gap-5 mb-10">
            <div className="bg-slate-800 p-5 rounded-xl">
              <h2 className="text-sm text-gray-400">Hire Probability</h2>
              <p className="text-3xl font-bold text-green-400">
                {report.ml_prediction.probability}%
              </p>
            </div>

            <div className="bg-slate-800 p-5 rounded-xl">
              <h2 className="text-sm text-gray-400">Technical Depth</h2>
              <p className="text-3xl font-bold">
                {report.dimensions.technical_depth}
              </p>
            </div>

            <div className="bg-slate-800 p-5 rounded-xl">
              <h2 className="text-sm text-gray-400">Problem Solving</h2>
              <p className="text-3xl font-bold">
                {report.dimensions.problem_solving}
              </p>
            </div>

            <div className="bg-slate-800 p-5 rounded-xl">
              <h2 className="text-sm text-gray-400">Project Maturity</h2>
              <p className="text-3xl font-bold">
                {report.dimensions.project_maturity}
              </p>
            </div>

            <div className="bg-slate-800 p-5 rounded-xl">
              <h2 className="text-sm text-gray-400">Learning Activity</h2>
              <p className="text-3xl font-bold">
                {report.dimensions.learning_activity}
              </p>
            </div>

            <div className="bg-slate-800 p-5 rounded-xl">
              <h2 className="text-sm text-gray-400">Engineering Presence</h2>
              <p className="text-3xl font-bold">
                {report.dimensions.engineering_presence}
              </p>
            </div>
          </div>

          {/* AI Prediction */}
          <div className="bg-purple-700 p-6 rounded-xl mb-10">
            <h2 className="text-2xl mb-3">AI Prediction</h2>

            <p className="text-xl">
              Candidate Status:{" "}
              {report.ml_prediction.probability >= 70
                ? "Strong Candidate"
                : report.ml_prediction.probability >= 50
                ? "Moderate Candidate"
                : "Needs Improvement"}
            </p>
            
 

  



            <p className="text-xl mt-2">
              Hiring Probability: {report.ml_prediction.probability}%
            </p>
          </div>

          {/* Skills */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-2xl mb-5">Skills</h2>

            <div className="flex gap-3 flex-wrap">
              {resumeData.skills?.map((skill,index)=>(
  <span
    key={index}
    className="bg-blue-600 px-4 py-2 rounded-full"
  >
    {skill}
  </span>
))}
            </div>
          </div>

          {/* Achievements */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-2xl mb-5">Achievements</h2>

            {resumeData.achievements?.length > 0 ? (
              resumeData.achievements.map((item, index) => (
                <p key={index} className="mb-3">
                  • {item}
                </p>
              ))
            ) : (
              <p>No achievements detected</p>
            )}
          </div>

          {/* Leadership */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-2xl mb-5">Leadership Experience</h2>

            {resumeData.leadership_roles?.length > 0 ? (
              resumeData.leadership_roles.map((item, index) => (
                <p key={index} className="mb-3">
                  • {item}
                </p>
              ))
            ) : (
              <p>No leadership experience detected</p>
            )}
          </div>

          {/* GitHub Analytics */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-2xl mb-5">GitHub Analytics</h2>

            <p>Total Repositories: {githubData.total_repositories}</p>
            <p>Total Stars: {githubData.total_stars}</p>
            <p>GitHub Quality Score: {githubData.github_quality_score}</p>


            <div className="mt-4">
              <h3 className="font-semibold mb-2">Languages</h3>

              <div className="flex flex-wrap gap-2">
                {Object.keys(githubData.languages || {}).map((lang) => (
                  <span
                    key={lang}
                    className="bg-slate-700 px-3 py-1 rounded-full"
                  >
                    {lang}
                  </span>
                ))}
              </div>
            </div>
          </div>

          {/* Technologies */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-2xl mb-5">Detected Technologies</h2>

            <div className="flex gap-3 flex-wrap">
              {githubData.detected_technologies?.map((tech, index) => (
                <span
                  key={index}
                  className="bg-green-600 px-4 py-2 rounded-full"
                >
                  {tech}
                </span>
              ))}
            </div>
          </div>

          {/* GitHub Projects */}
          {/* GitHub Projects */}
<div className="bg-slate-800 p-6 rounded-xl mb-10">

  <h2 className="text-2xl mb-5">
    GitHub Projects
  </h2>

  {githubData.projects?.map(
    (project, index) => (

      <div
        key={index}
        className="bg-slate-700 p-5 rounded-lg mb-5"
      >

        <h3 className="text-xl font-bold">
          {project.name}
        </h3>

        <p className="mt-2 text-slate-300">
          {project.description ||
            "No description available"}
        </p>

        <div className="mt-3">

          <p>
            <span className="font-semibold">
              Language:
            </span>{" "}
            {project.language || "N/A"}
          </p>

          <p>
            <span className="font-semibold">
              Stars:
            </span>{" "}
            {project.stars}
          </p>

          <p>
            <span className="font-semibold">
              Forks:
            </span>{" "}
            {project.forks}
          </p>

        </div>

        <div className="flex flex-wrap gap-2 mt-4">

          {project.technologies?.map(
            (tech, i) => (

              <span
                key={i}
                className="bg-purple-600 px-3 py-1 rounded-full text-sm"
              >
                {tech}
              </span>

            )
          )}

        </div>

        {project.ai_summary && (

          <div className="mt-5 bg-slate-800 p-4 rounded-lg">

            <h4 className="font-semibold text-blue-400 mb-2">
              AI Repository Summary
            </h4>

            <p className="text-slate-300 leading-7">
              {project.ai_summary}
            </p>

          </div>

        )}

        <div className="mt-4">

          <a
            href={project.repo_url}
            target="_blank"
            rel="noreferrer"
            className="text-blue-400 hover:text-blue-300"
          >
            View Repository →
          </a>

        </div>

      </div>

    )
  )}

</div>

          {/* LeetCode */}
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
            <h2 className="text-2xl mb-5">LeetCode Analysis</h2>

            <div className="grid md:grid-cols-5 gap-4 mb-6">
              <div className="bg-slate-700 p-4 rounded-lg">
                <p className="text-gray-400 text-sm">Solved</p>
                <p className="text-2xl font-bold">
                  {leetcodeData.problems_solved}
                </p>
              </div>

              <div className="bg-slate-700 p-4 rounded-lg">
                <p className="text-gray-400 text-sm">Easy</p>
                <p className="text-2xl font-bold">
                  {leetcodeData.easy}
                </p>
              </div>

              <div className="bg-slate-700 p-4 rounded-lg">
                <p className="text-gray-400 text-sm">Medium</p>
                <p className="text-2xl font-bold">
                  {leetcodeData.medium}
                </p>
              </div>

              <div className="bg-slate-700 p-4 rounded-lg">
                <p className="text-gray-400 text-sm">Hard</p>
                <p className="text-2xl font-bold">
                  {leetcodeData.hard}
                </p>
              </div>

              <div className="bg-slate-700 p-4 rounded-lg">
                <p className="text-gray-400 text-sm">Rating</p>
                <p className="text-2xl font-bold">
                  {leetcodeData.contest_rating}
                </p>
              </div>
            </div>

            <h3 className="text-xl font-bold mb-3">
              Recruiter Evaluation
            </h3>

            <p className="leading-8 text-slate-300">
              {report.leetcode_analysis}
            </p>

            <p className="mt-4 text-slate-400">
              Global Ranking: {leetcodeData.ranking || "N/A"}
            </p>
          </div>
          <div className="bg-slate-800 p-6 rounded-xl mb-10">
  <h2 className="text-2xl mb-5">
    GeeksforGeeks Analysis
  </h2>

  <div className="grid md:grid-cols-2 gap-4">

    <div className="bg-slate-700 p-4 rounded-lg">
      <p className="text-gray-400 text-sm">
        Username
      </p>

      <p className="text-2xl font-bold">
        {gfgData.username || "N/A"}
      </p>
    </div>

    <div className="bg-slate-700 p-4 rounded-lg">
      <p className="text-gray-400 text-sm">
        Coding Score
      </p>

      <p className="text-2xl font-bold">
        {gfgData.coding_score || 0}
      </p>
    </div>

  </div>
</div>

          {/* Strengths + Weaknesses */}
          <div className="grid md:grid-cols-2 gap-5">
            <div className="bg-slate-800 p-6 rounded-xl">
              <h2 className="text-2xl mb-5">Strengths</h2>

              {report.strengths?.map((item, index) => (
                <p key={index} className="mb-2">
                  • {item}
                </p>
              ))}
            </div>

            <div className="bg-slate-800 p-6 rounded-xl">
              <h2 className="text-2xl mb-5">Weaknesses</h2>

              {report.weaknesses?.map((item, index) => (
                <p key={index} className="mb-2">
                  • {item}
                </p>
              ))}
            </div>
          </div>

          {/* Recommendation */}
          <div className="bg-green-700 p-6 rounded-xl mt-10">
            <h2 className="text-2xl">Recommendation</h2>

            <p className="text-2xl font-bold mt-3">
              {report.recommendation === "Highly Recommended"
                ? "✅ Highly Recommended"
                : report.recommendation === "Recommended"
                ? "🟡 Recommended"
                : "⚠️ Needs Further Evaluation"}
            </p>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;