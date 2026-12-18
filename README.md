# Ivan Shevchuk

Іван Шевчук · Kraków, Poland · [Personal website](https://ivanshevchuk.dev/)

**Computer Science BEng student at AGH University of Krakow · GPA 4.32/5.00**

I’m looking for software engineering internships, especially in backend and systems. I’m interested in applied AI and currently studying Java, Spring Boot, and SQL.

<a href="https://ivanshevchuk.dev/#contact">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/link-contact-dark.svg">
    <img src="assets/link-contact-light.svg" alt="Contact Ivan about internships" width="140" height="44">
  </picture>
</a>
&nbsp;
<a href="https://ivanshevchuk.dev/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/link-portfolio-dark.svg">
    <img src="assets/link-portfolio-light.svg" alt="Portfolio" width="140" height="44">
  </picture>
</a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/project-art-dark.svg">
  <img src="assets/project-art-light.svg" alt="" width="948">
</picture>

[Engineering case studies](https://ivanshevchuk.dev/projects/) · [Technical writing](https://ivanshevchuk.dev/writing/) · [LinkedIn](https://www.linkedin.com/in/ivan-shevchuk-7b3484342/)

## Selected projects

### [Sealdesk](https://github.com/ivanshevchuk0/Sealdesk)

*Python · FastAPI*\
A HackYeah team project for the Goldman Sachs challenge. The gateway enforces tool policies outside the agent. I [extended request inspection and blocked dispatch when audit integrity checks fail](https://github.com/ivanshevchuk0/Sealdesk/commit/bb1525a067124a06da9141b4228759bd8ee8d843).

### [pthread-sort-scaling](https://github.com/ivanshevchuk0/pthread-sort-scaling)

*C · POSIX threads*\
A parallel sorter with a serial merge and correctness tests against `qsort`. For 65,536 elements and 16 workers, changing the partition from 256 to 64 subarrays cut median runtime from 51.63 ms to 24.40 ms in the recorded benchmark. [Scan versus heap merge](https://ivanshevchuk.dev/projects/pthread-sort-scaling/)

### [VisionLab](https://github.com/ivanshevchuk0/VisionLab)

*Python · OpenCV · NumPy*\
A webcam pipeline for HSV segmentation, mask refinement, and compositing. In synthetic-frame benchmarks, p95 processing latency rose from 18.81 ms at 720p to 39.12 ms at 1080p. [Region-of-interest experiment](https://ivanshevchuk.dev/projects/visionlab/)
