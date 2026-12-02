import "./styles/Work.css";
import WorkImage from "./WorkImage";
import gsap from "gsap";
import { useGSAP } from "@gsap/react";
import { MdArrowOutward } from "react-icons/md";
import { projectItems } from "../data/profile";

gsap.registerPlugin(useGSAP);

// The pinned horizontal scroll only makes sense with enough room. Below this
// width the cards simply stack (see Work.css).
const DESKTOP_QUERY = "(min-width: 1025px)";

const Work = () => {
  useGSAP(() => {
    const mm = gsap.matchMedia();

    mm.add(DESKTOP_QUERY, () => {
      // How far the card row has to travel so the last card ends up in view.
      const getTranslateX = () => {
        const boxes = document.getElementsByClassName("work-box");
        const container = document.querySelector(".work-container");
        if (!boxes.length || !container) return 0;
        const rectLeft = container.getBoundingClientRect().left;
        const rect = boxes[0].getBoundingClientRect();
        const parentWidth =
          boxes[0].parentElement?.getBoundingClientRect().width ?? 0;
        // Read a longhand side: Safari can return "" for the `padding`
        // shorthand, which turned the whole distance into NaN and collapsed
        // the pin's scroll space.
        const padding =
          (parseFloat(window.getComputedStyle(boxes[0]).paddingLeft) || 0) / 2;
        const distance =
          rect.width * boxes.length - (rectLeft + parentWidth) + padding;
        return Number.isFinite(distance) ? Math.max(distance, 0) : 0;
      };

      const timeline = gsap.timeline({
        scrollTrigger: {
          trigger: ".work-section",
          start: "top top",
          end: () => `+=${getTranslateX()}`,
          scrub: true,
          pin: true,
          id: "work",
          invalidateOnRefresh: true,
        },
      });

      timeline.to(".work-flex", {
        x: () => -getTranslateX(),
        ease: "none",
      });

      // No manual cleanup: mm.revert() below kills the trigger AND removes the
      // pin-spacer. Killing the trigger alone left a stale spacer behind, which
      // got nested inside a second one and pushed the next sections up.
    });

    return () => mm.revert();
  }, []);

  return (
    <div className="work-section" id="work">
      <div className="work-container section-container">
        <h2>
          My <span>Work</span>
        </h2>
        <div className="work-flex">
          {projectItems.map((project, index) => (
            <div className="work-box" key={project.title}>
              <WorkImage
                image={project.image}
                alt={project.alt}
                link={project.link}
              />
              <div className="work-info">
                <div className="work-title">
                  <h3>{String(index + 1).padStart(2, "0")}</h3>
                  <div>
                    <h4>{project.title}</h4>
                    <p>{project.category}</p>
                  </div>
                </div>
                <div className="work-block">
                  <h5>Problem</h5>
                  <p>{project.problem}</p>
                </div>
                <div className="work-block">
                  <h5>What I built</h5>
                  <p>{project.built}</p>
                </div>
                <div className="work-block">
                  <h5>My role</h5>
                  <p>{project.role}</p>
                </div>
                <div className="work-tools">
                  {project.tools.map((tool) => (
                    <span className="work-tag" key={tool}>
                      {tool}
                    </span>
                  ))}
                </div>
                <a
                  className="work-button"
                  href={project.link}
                  target="_blank"
                  rel="noreferrer"
                  data-cursor="disable"
                >
                  {project.linkLabel} <MdArrowOutward />
                </a>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Work;
