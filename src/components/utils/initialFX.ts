import { SplitText } from "gsap/SplitText";
import gsap from "gsap";
import { smoother } from "../Navbar";

export function initialFX() {
  document.body.style.overflowY = "auto";
  smoother.paused(false);
  document.getElementsByTagName("main")[0].classList.add("main-active");
  gsap.to("body", {
    backgroundColor: "#0b080c",
    duration: 0.5,
    delay: 1,
  });

  const landingText = new SplitText(
    [".landing-info h3", ".landing-intro h2", ".landing-intro h1"],
    {
      type: "chars,lines",
      linesClass: "split-line",
    }
  );
  gsap.fromTo(
    landingText.chars,
    { opacity: 0, y: 80, filter: "blur(5px)" },
    {
      opacity: 1,
      duration: 1.2,
      filter: "blur(0px)",
      ease: "power3.inOut",
      y: 0,
      stagger: 0.025,
      delay: 0.3,
    }
  );

  const TextProps = { type: "chars,lines", linesClass: "split-h2" };

  const topItems = gsap.utils.toArray<HTMLElement>(".landing-h2-top");
  const bottomItems = gsap.utils.toArray<HTMLElement>(".landing-h2-bottom");
  const topTexts = topItems.map((el) => el.textContent ?? "");
  const bottomTexts = bottomItems.map((el) => el.textContent ?? "");
  const topSplits = topItems.map((el) => new SplitText(el, TextProps));
  const bottomSplits = bottomItems.map((el) => new SplitText(el, TextProps));

  gsap.fromTo(
    bottomSplits[0].chars,
    { opacity: 0, y: 80, filter: "blur(5px)" },
    {
      opacity: 1,
      duration: 1.2,
      filter: "blur(0px)",
      ease: "power3.inOut",
      y: 0,
      stagger: 0.025,
      delay: 0.3,
    }
  );

  gsap.fromTo(
    ".landing-info-h2",
    { opacity: 0, y: 30 },
    {
      opacity: 1,
      duration: 1.2,
      ease: "power1.inOut",
      y: 0,
      delay: 0.8,
    }
  );
  gsap.fromTo(
    [".header", ".icons-section", ".nav-fade"],
    { opacity: 0 },
    {
      opacity: 1,
      duration: 1.2,
      ease: "power1.inOut",
      delay: 0.1,
    }
  );

  loopTitles(topSplits, topTexts);
  loopTitles(bottomSplits, bottomTexts);
}

const HOLD = 4; // seconds each title stays on screen
const STEP = 7; // seconds from one title change to the next (HOLD + roll time)
const ROLL = 1.2;
const OFFSET = 80; // px a character travels while rolling in or out

/**
 * Rolls through the titles one after another, forever. Every title is its own
 * absolutely positioned item. The visible one rolls up and out while the next
 * rolls up from below. If two neighbouring titles read the same, they swap
 * instantly so the text doesn't needlessly re-animate.
 */
function loopTitles(splits: SplitText[], texts: string[]) {
  const count = splits.length;
  if (count < 2) return;

  splits.forEach((split, i) => {
    if (i > 0) gsap.set(split.chars, { y: OFFSET });
  });

  const tl = gsap.timeline({ repeat: -1 });
  splits.forEach((current, i) => {
    const nextIndex = (i + 1) % count;
    const next = splits[nextIndex];
    const same = texts[i] === texts[nextIndex];
    const at = i * STEP + HOLD;
    const roll = {
      duration: same ? 0.001 : ROLL,
      ease: "power3.inOut",
      stagger: same ? 0 : 0.1,
      immediateRender: false,
    };

    tl.fromTo(current.chars, { y: 0 }, { y: -OFFSET, ...roll }, at).fromTo(
      next.chars,
      { y: OFFSET },
      { y: 0, ...roll },
      at
    );
  });
}
