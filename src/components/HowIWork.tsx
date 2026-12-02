import { useRef } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";
import "./styles/HowIWork.css";
import { processSteps } from "../data/profile";

gsap.registerPlugin(useGSAP, ScrollTrigger);

const HowIWork = () => {
  const sectionRef = useRef<HTMLDivElement>(null);

  useGSAP(
    () => {
      const tl = gsap.timeline({
        scrollTrigger: {
          trigger: ".how-section",
          start: "top 75%",
          end: "center 55%",
          scrub: true,
          invalidateOnRefresh: true,
        },
      });
      tl.fromTo(
        ".how-line",
        { scaleX: 0 },
        { scaleX: 1, duration: 1, ease: "none" },
        0
      ).fromTo(
        ".how-step",
        { opacity: 0, y: 60 },
        { opacity: 1, y: 0, duration: 0.6, stagger: 0.25, ease: "power2.out" },
        0
      );
    },
    { scope: sectionRef }
  );

  return (
    <div className="how-section section-container" id="how" ref={sectionRef}>
      <div className="how-container">
        <h2 className="title">
          How I <span>Work</span>
        </h2>
        <div className="how-steps">
          <div className="how-line"></div>
          {processSteps.map((item) => (
            <div className="how-step" key={item.step}>
              <div className="how-step-head">
                <span className="how-step-num">{item.step}</span>
                <h3>{item.title}</h3>
              </div>
              <p className="how-step-desc">{item.description}</p>
              <h5>From my work</h5>
              <p className="how-step-example">{item.example}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default HowIWork;
