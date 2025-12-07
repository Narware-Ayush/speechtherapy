import React, { useState } from "react";
//import axios from "axios";
import api from "../api";
import { useEffect } from "react";

const Dashboard = () => {
  const [audioFile, setAudioFile] = useState(null);
  const [responseMsg, setResponseMsg] = useState("");
  const[sentences,setSentences]=useState("");

  const handleFileChange = (e) => {
    setAudioFile(e.target.files[0]);
  };

  useEffect(() => {
    api.get("/sentences").then((res) => {
      console.log("Sentences from server:", res.data);
      setSentences(res.data);
    });
  }, []);

  const handleSubmit = async () => {
    if (!audioFile) {
      setResponseMsg("Please select an audio file");
      return;
    }

    const formData = new FormData();
    formData.append("audio", audioFile);
    formData.append("user_id","owxwxn122");
    console.log("Uploading filehhhhhhhhh:", formData.get("audio"));

    try {
      const res = await api.post(
  "/assessment/upload",
  formData
);

      console.log("Server response:", res.data);

      setResponseMsg("Upload successful!  " + res.data.message);
    } catch (error) {
      console.error(error);
      setResponseMsg("Error uploading file");
    }
  };

  return (
    <div style={{ padding: "20px" }}>
    <h2>{sentences}</h2>
      <h2>Upload Audio for Assessment</h2>

      <input type="file" accept="audio/*" onChange={handleFileChange} />

      <button onClick={handleSubmit} style={{ display: "block", marginTop: "10px" }}>
        Submit
      </button>

      {responseMsg && <p>{responseMsg}</p>}
    </div>
  );
};

export default Dashboard;