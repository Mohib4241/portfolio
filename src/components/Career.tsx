import "./styles/Career.css";
import { careerItems } from "../data/profile";

const Career = () => {
  return (
    <div className="career-section section-container">
      <div className="career-container">
        <h2>
          My career <span>&</span>
          <br /> experience
        </h2>
        <div className="career-info">
          <div className="career-timeline">
            <div className="career-dot"></div>
          </div>
          {careerItems.map((item) => (
            <div className="career-info-box" key={`${item.role}-${item.company}-${item.year}`}>
              <div className="career-info-in">
                <div className="career-role">
                  <h4>{item.role}</h4>
                  <h5>{item.company}</h5>
                </div>
                <h3>
                  {item.year.split(" — ").map((part, i, parts) => (
                    <span className="career-date-part" key={part}>
                      {i < parts.length - 1 ? `${part} —` : part}{" "}
                    </span>
                  ))}
                </h3>
              </div>
              <p>{item.description}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Career;
