import { useEffect, useState } from "react";
import { collection, getDocs } from "firebase/firestore";
import { db } from "../firebase";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {

  const [drives, setDrives] = useState([]);

  const navigate = useNavigate();

  useEffect(() => {
    fetchDrives();
  }, []);

  const fetchDrives = async () => {

    const snapshot = await getDocs(
      collection(
        db,
        "recruitment_drives"
      )
    );

    setDrives(
      snapshot.docs.map((doc) => ({
        id: doc.id,
        ...doc.data()
      }))
    );
  };

  return (

    <div className="min-h-screen bg-slate-900 text-white p-10">

      <div className="flex justify-between items-center mb-10">

        <div>

          <h1 className="text-4xl font-bold">
            Recruitment Dashboard
          </h1>

          <p className="text-gray-400 mt-2">
            Manage hiring drives and candidate analysis
          </p>

        </div>

        <button
          onClick={() =>
            navigate("/create-drive")
          }
          className="bg-green-600 hover:bg-green-700 px-6 py-3 rounded-lg"
        >
          + Create Recruitment Drive
        </button>

      </div>

      {drives.length === 0 ? (

        <div className="bg-slate-800 p-10 rounded-xl text-center">

          <h2 className="text-2xl font-bold">
            No Recruitment Drives Found
          </h2>

          <p className="text-gray-400 mt-3">
            Create your first hiring drive.
          </p>

        </div>

      ) : (

        <div className="grid md:grid-cols-2 gap-6">

          {drives.map((drive) => (

            <div
              key={drive.id}
              className="bg-slate-800 p-6 rounded-xl"
            >

              <h2 className="text-2xl font-bold">
                {drive.jobRole}
              </h2>

              <p className="mt-3 text-gray-300">
                Created By:
                {" "}
                {drive.createdBy}
              </p>

              <p className="text-gray-300">
                Position:
                {" "}
                {drive.position}
              </p>

              <p className="mt-4 text-gray-400">
                {drive.description}
              </p>

              <div className="mt-5">

                <h3 className="font-semibold mb-3">
                  Evaluation Sources
                </h3>

                <div className="flex flex-wrap gap-2">

                  {drive.selectedFields?.map(
                    (source) => (

                      <span
                        key={source}
                        className="bg-blue-600 px-3 py-1 rounded-full text-sm"
                      >
                        {source}
                      </span>

                    )
                  )}

                </div>

              </div>

              <button
                onClick={() =>
                  navigate(
                    `/analyze/${drive.id}`
                  )
                }
                className="bg-purple-600 hover:bg-purple-700 mt-6 px-5 py-3 rounded-lg"
              >
                Analyze Candidate
              </button>

            </div>

          ))}

        </div>

      )}

    </div>

  );
}