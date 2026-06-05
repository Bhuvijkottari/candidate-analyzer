import { useState } from "react";

import {
  createUserWithEmailAndPassword
} from "firebase/auth";

import {
  doc,
  setDoc
} from "firebase/firestore";

import { auth, db } from "../firebase";

import { useNavigate } from "react-router-dom";

export default function Register() {

  const navigate = useNavigate();

  const [companyName, setCompanyName] =
    useState("");

  const [email, setEmail] =
    useState("");

  const [password, setPassword] =
    useState("");

  const registerUser = async () => {

    try {

      const userCredential =
        await createUserWithEmailAndPassword(
          auth,
          email,
          password
        );

      await setDoc(
        doc(
          db,
          "users",
          userCredential.user.uid
        ),
        {
          companyName,
          email
        }
      );

      alert("Account Created");

      navigate("/login");

    } catch (error) {

      alert(error.message);

    }
  };

  return (

    <div className="min-h-screen flex items-center justify-center bg-slate-900">

      <div className="bg-slate-800 p-8 rounded-xl w-[450px]">

        <h1 className="text-3xl text-black mb-6">
          Create Account
        </h1>

        <input
          placeholder="Company / Institution"
          className="w-full p-3 mb-3 rounded text-black"
          onChange={(e) =>
            setCompanyName(e.target.value)
          }
        />

        <input
          placeholder="Email"
          className="w-full p-3 mb-3 rounded text-black"
          onChange={(e) =>
            setEmail(e.target.value)
          }
        />

        <input
          type="password"
          placeholder="Password"
          className="w-full p-3 mb-3 rounded text-black"
          onChange={(e) =>
            setPassword(e.target.value)
          }
        />

        <button
          onClick={registerUser}
          className="bg-green-600 w-full py-3 rounded"
        >
          Create Account
        </button>

      </div>

    </div>
  );
}