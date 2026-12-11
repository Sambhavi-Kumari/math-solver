# SymSolver Studio — Symbolic Calculus & Linear Algebra Engine

**Live Web App:** [https://sambhavi-kumari.github.io/math-solver/](https://sambhavi-kumari.github.io/math-solver/)

SymSolver Studio is a full-stack interactive mathematics solver built for Engineering Mathematics workflows. It combines a visual LaTeX math keyboard, an interactive 3D revolving mathematics globe, and a dual-engine symbolic architecture that pairs a **Python FastAPI + SymPy** backend with an instant **in-browser Computer Algebra System (CAS)** fallback.

---

## Key Mathematical Pathways

1. **Symbolic Differentiation (`d/dx`)** — Computes exact 1st, 2nd, and 3rd-order derivatives across customizable variables ($x, y, t, \theta$).
2. **Definite & Indefinite Integration (`∫ dx`)** — Evaluates symbolic antiderivatives ($+ C$) as well as exact definite integrals $\int_a^b f(x)\,dx$.
3. **Polynomial Roots & Factorization (`P(x) = 0`)** — Extracts all real and complex conjugate roots (with multiplicity), quadratic discriminant nature ($\Delta = b^2 - 4ac$), and complete linear factorization using the **Durand–Kerner** simultaneous root-finding algorithm. Supports both symbolic expressions and a degree-configurable Coefficient Builder.
4. **Algebraic Equation Solver (`x = ?`)** — Isolates variables symbolically to find exact algebraic solutions.
5. **Calculus Limits (`lim`)** — Evaluates two-sided and one-sided limits ($x \to a^+$, $x \to a^-$), including indeterminate forms ($0/0$, $\infty/\infty$) and limits at infinity.
6. **Row Echelon Form & Matrix Rank (`[A]`)** — Reduces matrices of dimensions $2\times 2$ through $5\times 5$ to **Row Echelon Form (REF)** via Gaussian forward elimination, explicitly counting non-zero rows to prove $\text{Rank}(A)$ alongside $\det(A)$ for square matrices.

---

## Tech Stack

- **Backend (Local Symbolic Kernel):** Python, FastAPI, Uvicorn, SymPy (`parse_latex`), ANTLR4
- **Frontend & Typesetting:** HTML5, Tailwind CSS, MathLive (visual math keyboard), KaTeX (LaTeX rendering)
- **Client-Side CAS & 3D Graphics:** Nerdamer CAS, Three.js (interactive 3D orbiting math sphere)

---

## Running the Local Python SymPy Server

While the hosted web app runs automatically in **Browser CAS** mode, you can connect it to the local Python `SymPy` backend on your machine:

```bash
# 1. Clone the repository
git clone https://github.com/Sambhavi-Kumari/math-solver.git
cd math-solver

# 2. Create and activate a virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the FastAPI server
uvicorn main:app --reload
```

Once `uvicorn` is running on `http://127.0.0.1:8000`, open `index.html`—the top-right status pill will automatically switch to **SymPy Local**.
