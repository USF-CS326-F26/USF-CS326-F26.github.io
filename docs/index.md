---
hide:
  - toc
---

# Schedule

<div class="schedule-table-container">
<table class="schedule-table" id="schedule-table">
<thead>
<tr>
  <th data-sort-method="none" id="week-header" class="sortable-week">Week <span class="sort-indicator">⇅</span></th>
  <th data-sort-method="none">Date</th>
  <th data-sort-method="none">Topic</th>
  <th data-sort-method="none">Links</th>
</tr>
</thead>
<tbody>
{% for week_data in weeks %}
  {% set days_in_order = [
    ('tuesday', week_data.tuesday, 'Tuesday'),
    ('thursday', week_data.thursday, 'Thursday'),
    ('friday', week_data.friday, 'Friday')
  ] %}
  {% set existing_days = days_in_order | selectattr('1') | list %}
  {% if existing_days %}
  {% set week_days = existing_days | selectattr('1.date') | list %}
  {% for day_key, day_data, day_name in existing_days %}
  <tr class="day-row"{% if loop.first %} id="week-{{ week_data.week }}"{% endif %}>
    {% if loop.first %}
    <td class="week-number" rowspan="{{ week_days | length }}">
      <strong>{{ week_data.week }}</strong>
    </td>
    {% endif %}
    <td class="date-cell">
      <div class="date-info">
        <strong>{{ day_data.date }}</strong>
        <small>{{ day_name }}</small>
      </div>
    </td>
    <td class="topic-cell">
      <div class="session-content">
        <h4 class="session-topic">
          {% if day_data.type == 'lecture' %}
          <span class="label label-green">LEC</span>
          {% elif day_data.type == 'exercise' %}
          <span class="label label-purple">EXERCISE</span>
          {% elif day_data.type == 'exam' %}
          <span class="label label-red">EXAM</span>
          {% elif day_data.type == 'holiday' %}
          <span class="label label-yellow">NO CLASS</span>
          {% endif %}
          {{ day_data.topic }}
        </h4>
        {% if day_data.due %}
        <div class="due-item">
          <span class="label label-due">SUBMIT</span> {{ day_data.due }}
        </div>
        {% endif %}
        {% if day_data.section_01 or day_data.section_02 %}
        <div class="session-resources">
          {% for label, section in [('Sec01', day_data.section_01), ('Sec02', day_data.section_02)] %}
          {% if section %}
          <div class="section-resources">
            <strong>{{ label }}:</strong>
            {% if section.recording %}
            <a href="{{ section.recording }}" class="resource-link" target="_blank" rel="noopener noreferrer">Recording</a>
            {% endif %}
            {% for url in section.recordings or [] %}
            <a href="{{ url }}" class="resource-link" target="_blank" rel="noopener noreferrer">Recording {{ loop.index }}</a>
            {% endfor %}
            {% if section.notes %}
            <!-- Notes filenames carry spaces; encode them rather than emitting a bare space in the href. -->
            <a href="{{ section.notes | urlencode }}" class="resource-link">Notes</a>
            {% endif %}
            {% if section.summary %}
            <a href="{{ section.summary }}" class="resource-link">Summary</a>
            {% endif %}
          </div>
          {% endif %}
          {% endfor %}
        </div>
        {% endif %}
      </div>
    </td>
    <td class="links-cell">
      {% if day_data.links %}
      <div class="links-list">
        {% for link in day_data.links %}
        <div class="link-item">
          {% if link.url %}
          <a href="{{ link.url }}" class="link-item-link"{% if link.url.startswith('http') %} target="_blank" rel="noopener noreferrer"{% endif %}>{{ link.text }}</a>
          {% else %}
          <span class="link-item-name">{{ link.text }}</span>
          {% endif %}
        </div>
        {% endfor %}
      </div>
      {% endif %}
    </td>
  </tr>
  {% endfor %}
  {% endif %}
{% endfor %}
</tbody>
</table>
</div>

!!! info "How this course runs"
    **Tuesday is lecture. Thursday and Friday are exercise sessions.** In
    Week 15, Tuesday is an exercise session too. Every
    line of code in this course is written in the room, on the classroom
    network — join **cs326** and sign in once per laptop at
    [signin.cs326](guides/classroom-network.md). Read the **Prep** page before
    each session. The session's
    exercise is released when the session starts; run `oslings submit`
    before you leave, passed or not. **SUBMIT** lists what each session
    releases.

    Each week's **Lecture** is linked on its Tuesday row and is about that
    week's Thursday and Friday exercises: read its **Essentials** before
    Tuesday. Week 9's lecture is given on Tue Oct 13, before fall break, and
    its sessions link back to it. Week 15's lecture is given on Tue Nov 24,
    before Thanksgiving. Its Tue Dec 1, Thu Dec 3 and Fri Dec 4 are exercise
    sessions, each opening with a short talk: Tuesday's row links back to the
    lecture, and Thursday's and Friday's rows link their **Reading**.

    An **Explainer** on an exercise row is an interactive page, on claude.ai,
    about what that session works with: its exercise, or the `ulib` code it
    builds on. Through Week 6 they walk through code, for review; Week 7's,
    Week 9's, Week 10's, Week 11's, Week 12's and Week 15's show the machine's state and no solution code, and
    are for before the session (Week 7's before the lecture too), in the order
    **Watch first** gives on the lecture's row. An explainer opens without a Claude account,
    and it is for use outside a session: the **cs326** network does not reach
    it. A **Video** is a narrated walk through an explainer, served from this
    site, but it too is for use outside a session.

    Did not finish? Complete it at a **make-up session** — office hours, on
    the **cs326** network — for three quarters of the exercise half, or
    anywhere else for half, until the solution ships with the next session.

---

*Last updated: {{ now().strftime('%B %d, %Y') }}*
