import { useState } from "react";
import { db } from "../firebase";
import {
  collection,
  addDoc,
  serverTimestamp
} from "firebase/firestore";
import { useNavigate } from "react-router-dom";

function CreateDrive() {

  const navigate = useNavigate();

  const [createdBy, setCreatedBy] = useState("");
  const [position, setPosition] = useState("");
  const [jobRole, setJobRole] = useState("");
  const [description, setDescription] = useState("");

  const [selectedFields, setSelectedFields] =
    useState(["resume"]);

  const fieldOptions = [
    {
      value: "resume",
      label: "Resume"
    },
    {
      value: "github",
      label: "GitHub"
    },
    {
      value: "leetcode",
      label: "LeetCode"
    },
    {
      value: "linkedin",
      label: "LinkedIn"
    },
    {
      value: "instagram",
      label: "Instagram"
    },
    {
      value: "hackerrank",
      label: "HackerRank"
    },
    {
      value: "codechef",
      label: "CodeChef"
    },
    {
      value: "testscore",
      label: "Test Score"
    },
    {
      value: "googlescholar",
      label: "Google Scholar"
    },
    {
      value: "gfg",
      label: "GeeksForGeeks"
    }
  ];

  const handleCheckbox = (field) => {

    if (selectedFields.includes(field)) {

      setSelectedFields(
        selectedFields.filter(
          item => item !== field
        )
      );

    } else {

      setSelectedFields([
        ...selectedFields,
        field
      ]);

    }
  };

  const handleSubmit = async () => {

    if (
      !createdBy.trim() ||
      !position.trim() ||
      !jobRole.trim()
    ) {

      alert(
        "Please fill all required fields"
      );

      return;
    }

    try {

      await addDoc(
        collection(
          db,
          "recruitment_drives"
        ),
        {
          createdBy,
          position,
          jobRole,
          description,
          selectedFields,
          createdAt:
            serverTimestamp()
        }
      );

      alert(
        "Recruitment Drive Created Successfully"
      );

      navigate("/dashboard");

    } catch (error) {

      console.error(error);

      alert(
        "Failed to create drive"
      );
    }
  };

  return (

    <div className="min-h-screen bg-slate-900 text-white p-10">

      <div className="max-w-5xl mx-auto bg-slate-800 p-8 rounded-2xl shadow-xl">

        <h1 className="text-4xl font-bold mb-8">
          Create Recruitment Drive
        </h1>

        <div className="grid md:grid-cols-2 gap-5">

          <input
            type="text"
            placeholder="Created By"
            value={createdBy}
            onChange={(e) =>
              setCreatedBy(
                e.target.value
              )
            }
            className="p-3 rounded-lg bg-white text-black"
          />

          <input
            type="text"
            placeholder="Position In Company"
            value={position}
            onChange={(e) =>
              setPosition(
                e.target.value
              )
            }
            className="p-3 rounded-lg bg-white text-black"
          />

        </div>

        <input
          type="text"
          placeholder="Job Role"
          value={jobRole}
          onChange={(e) =>
            setJobRole(
              e.target.value
            )
          }
          className="w-full mt-5 p-3 rounded-lg bg-white text-black"
        />

        <textarea
          rows="6"
          placeholder="Job Description"
          value={description}
          onChange={(e) =>
            setDescription(
              e.target.value
            )
          }
          className="w-full mt-5 p-3 rounded-lg bg-white text-black"
        />

        <h2 className="text-2xl font-bold mt-8 mb-5">
          Candidate Evaluation Sources
        </h2>

        <div className="grid md:grid-cols-3 gap-4">

          {fieldOptions.map((field) => (

            <label
              key={field.value}
              className="bg-slate-700 p-4 rounded-xl flex items-center gap-3 cursor-pointer hover:bg-slate-600 transition"
            >

              <input
                type="checkbox"
                checked={
                  selectedFields.includes(
                    field.value
                  )
                }
                onChange={() =>
                  handleCheckbox(
                    field.value
                  )
                }
              />

              <span>
                {field.label}
              </span>

            </label>

          ))}

        </div>

        <button
          onClick={handleSubmit}
          className="mt-8 bg-green-600 hover:bg-green-700 px-8 py-3 rounded-xl font-semibold"
        >
          Create Drive
        </button>

      </div>

    </div>

  );
}

export default CreateDrive;