import React, { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [courses, setCourses] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/courses/")
      .then((response) => response.json())
      .then((data) => setCourses(data));
  }, []);

  return (
    <div className="app">
      <header>
        <h1>EduConnect</h1>
        <p className="tagline">Your Gateway to Learning</p>
      </header>

      <main>
        <h2>Available Courses</h2>
        <div className="course-list">
          {courses.map((course) => (
            <div className="course-card" key={course.id}>
              <h3>{course.title}</h3>
              <p>{course.description}</p>
              <button className="btn">Enroll</button>
            </div>
          ))}
        </div>
      </main>

      <footer>
        <p>© 2025 EduConnect. All rights reserved.</p>
      </footer>
    </div>
  );
}

export default App;
