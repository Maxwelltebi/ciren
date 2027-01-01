import event from "../data/pythonFoundations.json";
import PageIntro from "../components/PageIntro";
import SectionNav from "../components/SectionNav";
import SectionHeading from "../components/SectionHeading";

const PATH = "/events/python-foundations/";

export default function PythonFoundationsPage() {
  const { conduct, registration } = event;
  const emailLink = (
    <a className="event-email" href={`mailto:${event.email}`}>
      {event.email}
    </a>
  );
  return (
    <>
      <PageIntro
        eyebrow={event.series}
        title={event.title}
        intro={event.intro}
        image="/assets/images/events/hacktoberfest-hack-day-accra/hf-23.webp"
        imageAlt="Participants focused on their code at a sticker-covered laptop"
        caption="Students coding at Hacktoberfest Hack Day Accra"
      >
        <a href={`${PATH}#register`} className="site-button">
          How to register
        </a>
        <a
          href={`${PATH}#code-of-conduct`}
          className="site-button site-button-outline"
        >
          Code of Conduct
        </a>
      </PageIntro>
      <SectionNav
        label="Event sections"
        items={[
          { label: "Details", href: `${PATH}#details` },
          { label: "Schedule", href: `${PATH}#schedule` },
          { label: "Registration", href: `${PATH}#register` },
          { label: "Code of Conduct", href: `${PATH}#code-of-conduct` },
        ]}
      />
      <section className="editorial-section" id="details">
        <div className="site-container">
          <SectionHeading eyebrow="Event details" title="When and where" />
          <dl className="event-details">
            {event.details.map((item) => (
              <div key={item.label}>
                <dt>{item.label}</dt>
                <dd>{item.value}</dd>
                <dd className="event-note">{item.note}</dd>
              </div>
            ))}
          </dl>
          <div className="editorial-grid-two event-gap">
            <div className="event-text">
              <h3>What you will learn</h3>
              <ul>
                {event.outcomes.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>
            <div className="event-text">
              <h3>Who can attend</h3>
              {event.audience.map((text) => (
                <p key={text}>{text}</p>
              ))}
            </div>
          </div>
        </div>
      </section>
      <section className="editorial-section editorial-dark" id="schedule">
        <div className="site-container">
          <SectionHeading
            eyebrow="Schedule"
            title="What happens each day"
            intro="Each day has 6.5 hours of teaching, not counting breaks."
          />
          <div className="editorial-grid-two">
            {event.days.map((day) => (
              <div className="event-day" key={day.title}>
                <h3>{day.title}</h3>
                <p>{day.date}</p>
                <dl>
                  {day.sessions.map((session) => (
                    <div key={session.time}>
                      <dt>{session.time}</dt>
                      <dd>{session.topic}</dd>
                    </div>
                  ))}
                </dl>
              </div>
            ))}
          </div>
        </div>
      </section>
      <section className="editorial-section" id="register">
        <div className="site-container">
          <SectionHeading eyebrow="Registration" title={registration.title} />
          <p className="section-description">
            {registration.text} {emailLink}.
          </p>
        </div>
      </section>
      <section
        className="editorial-section editorial-soft"
        id="code-of-conduct"
      >
        <div className="site-container">
          <SectionHeading
            eyebrow="Safety at our events"
            title="Code of Conduct"
            intro={conduct.intro}
          />
          <div className="editorial-grid-two">
            <div className="event-text">
              <h3>We do not allow</h3>
              <ul>
                {conduct.notAllowed.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </div>
            <div className="event-text event-report">
              <h3>Report a problem</h3>
              <p>
                Tell an organizer at the event, or email {emailLink} with the
                subject “Code of Conduct report”.
              </p>
              {conduct.response.map((text) => (
                <p key={text}>{text}</p>
              ))}
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
