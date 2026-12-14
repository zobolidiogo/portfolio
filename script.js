document.getElementById("year").textContent = new Date().getFullYear();

const navbar = document.getElementById("navbar");
const toTop = document.getElementById("toTop");

window.addEventListener("scroll", () => {
  navbar.classList.toggle("scrolled", window.scrollY > 40);
  toTop.classList.toggle("visible", window.scrollY > 500);
});

toTop.addEventListener("click", () => {
  window.scrollTo({ top: 0, behavior: "smooth" });
});

const hamburger = document.getElementById("hamburger");
const navLinks = document.getElementById("navLinks");

hamburger.addEventListener("click", () => {
  navLinks.classList.toggle("open");
});

navLinks.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => navLinks.classList.remove("open"));
});

/*
  Conector discreto de promoção.
  Identifica experiências consecutivas da mesma empresa
  e cria uma conexão visual minimalista.
*/

const expList = document.getElementById("expList");

if (expList) {
  const cards = Array.from(expList.querySelectorAll(".exp-card"));

  const normalize = (value) =>
    (value || "").trim().toLowerCase();

  cards.forEach((card, i) => {
    const older = cards[i + 1];

    if (!older) return;

    const company = normalize(card.dataset.company);

    if (!company || company !== normalize(older.dataset.company)) {
      return;
    }

    const roleNow = card.querySelector("h3").textContent.trim();
    const roleBefore = older.querySelector("h3").textContent.trim();

    const link = document.createElement("div");

    link.className = "promo-link";

    link.setAttribute("role", "note");

    link.setAttribute(
      "aria-label",
      "Promoção de " + roleBefore + " para " + roleNow
    );

    const connector = document.createElement("span");

    connector.className = "promo-connector";

    connector.setAttribute("aria-hidden", "true");

    const label = document.createElement("span");

    label.className = "promo-label";

    label.textContent =
      "Promovido de " + roleBefore + " para " + roleNow;

    link.append(connector, label);

    card.after(link);
  });
}

/*
  Animação de entrada dos elementos.
*/

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");

        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.12 }
);

document.querySelectorAll(".reveal").forEach((el) => {
  observer.observe(el);
});

/*
  Modal de visualização de diplomas/documentos em PNG.
*/

const docModal = document.getElementById("docModal");
const docModalImage = document.getElementById("docModalImage");
const docModalTitle = document.getElementById("docModalTitle");

if (docModal && docModalImage) {
  const openDocModal = (src, title) => {
    docModalTitle.textContent = title || "Documento";
    docModalImage.src = src;
    docModalImage.alt = title || "Visualização do documento";
    docModal.hidden = false;
    document.body.style.overflow = "hidden";
  };

  const closeDocModal = () => {
    docModal.hidden = true;
    docModalImage.src = "";
    document.body.style.overflow = "";
  };

  document.querySelectorAll("[data-doc]").forEach((trigger) => {
    trigger.addEventListener("click", () => {
      openDocModal(trigger.dataset.doc, trigger.dataset.docTitle);
    });
  });

  docModal.querySelectorAll("[data-close-modal]").forEach((closer) => {
    closer.addEventListener("click", closeDocModal);
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !docModal.hidden) {
      closeDocModal();
    }
  });
}