import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Ring

/-! RL-551 (2026-12-10). GLOSSARY E15 corollary, rank-free form.
Lemma: if S M = 1 with S, M entrywise non-negative (square, real), each row of S has at most one non-zero cell
and two different rows have their non-zero cells in different columns (S is monomial). -/

open Matrix

variable {n : Type*} [Fintype n] [DecidableEq n]

theorem row_at_most_one (S M : Matrix n n ℝ) (hS : ∀ i j, 0 ≤ S i j) (hM : ∀ i j, 0 ≤ M i j)
    (h : S * M = 1) (i j j' : n) (hj : S i j ≠ 0) (hj' : S i j' ≠ 0) : j = j' := by
  have h' : M * S = 1 := (Matrix.mul_eq_one_comm_of_equiv (Equiv.refl n)).mp h
  -- every term of an off-diagonal entry of S * M is zero
  have off : ∀ l, l ≠ i → M j l = 0 := by
    intro l hl
    have e : (S * M) i l = 0 := by rw [h, Matrix.one_apply_ne hl.symm]
    rw [Matrix.mul_apply] at e
    have hz := (Finset.sum_eq_zero_iff_of_nonneg (fun x _ => mul_nonneg (hS i x) (hM x l))).mp e j
      (Finset.mem_univ _)
    rcases mul_eq_zero.mp hz with h0 | h0
    · exact absurd h0 hj
    · exact h0
  -- (M * S) j j' collapses to the single term l = i
  have col : ∀ k, (M * S) j k = M j i * S i k := by
    intro k
    rw [Matrix.mul_apply, Finset.sum_eq_single i]
    · intro l _ hl; rw [off l hl, zero_mul]
    · intro hi; exact absurd (Finset.mem_univ i) hi
  by_contra hne
  have e1 : (M * S) j j = 1 := by rw [h', Matrix.one_apply_eq]
  have e2 : (M * S) j j' = 0 := by rw [h', Matrix.one_apply_ne hne]
  rw [col] at e1 e2
  rcases mul_eq_zero.mp e2 with h0 | h0
  · rw [h0, zero_mul] at e1; exact zero_ne_one e1
  · exact hj' h0

theorem rows_distinct_columns (S M : Matrix n n ℝ) (h : S * M = 1) (i i' j : n)
    (hi : S i j ≠ 0) (hrow : ∀ k, k ≠ j → S i k = 0) (hrow' : ∀ k, k ≠ j → S i' k = 0) :
    i = i' := by
  have single : ∀ r, (∀ k, k ≠ j → S r k = 0) → ∀ l, (S * M) r l = S r j * M j l := by
    intro r hr l
    rw [Matrix.mul_apply, Finset.sum_eq_single j]
    · intro k _ hk; rw [hr k hk, zero_mul]
    · intro hj; exact absurd (Finset.mem_univ j) hj
  by_contra hne
  have e1 : (S * M) i' i' = 1 := by rw [h, Matrix.one_apply_eq]
  have e2 : (S * M) i i' = 0 := by rw [h, Matrix.one_apply_ne hne]
  rw [single i' hrow'] at e1
  rw [single i hrow] at e2
  rcases mul_eq_zero.mp e2 with h0 | h0
  · exact hi h0
  · rw [h0, mul_zero] at e1; exact zero_ne_one e1

/-! Main theorem (rank-free E15 corollary). Facet A (entities m) and facet C (entities p) share the relational matrix
X_{r2} = U_A · diag(d) · U_Cᵀ, d > 0. Every community k has a pure entity a k in A (row cA k · e_k) and c k in C.
Any exact alternative non-negative description U_A' · Z' · U_C'ᵀ of the same reconstruction keeps each pure A-entity
pure: its new row has at most one non-zero cell. -/

section Main
variable {m p K : Type*} [Fintype m] [Fintype p] [Fintype K] [DecidableEq K]

theorem anchors_stay_pure (UA : Matrix m K ℝ) (UC : Matrix p K ℝ) (d : K → ℝ) (hd : ∀ k, 0 < d k)
    (a : K → m) (c : K → p) (cA cC : K → ℝ) (hcA : ∀ k, 0 < cA k) (hcC : ∀ k, 0 < cC k)
    (hUA : ∀ k j, UA (a k) j = if j = k then cA k else 0)
    (hUC : ∀ k j, UC (c k) j = if j = k then cC k else 0)
    (UA' : Matrix m K ℝ) (Z' : Matrix K K ℝ) (UC' : Matrix p K ℝ)
    (h0A : ∀ i j, 0 ≤ UA' i j) (h0Z : ∀ i j, 0 ≤ Z' i j) (h0C : ∀ i j, 0 ≤ UC' i j)
    (heq : UA' * Z' * UC'ᵀ = UA * diagonal d * UCᵀ) :
    ∀ k j j', UA' (a k) j ≠ 0 → UA' (a k) j' ≠ 0 → j = j' := by
  intro k j j' hj hj'
  set e : K → ℝ := fun l => cA l * d l * cC l with he
  have hepos : ∀ l, 0 < e l := fun l => mul_pos (mul_pos (hcA l) (hd l)) (hcC l)
  set S : Matrix K K ℝ := Matrix.of fun k j => UA' (a k) j with hSdef
  set M : Matrix K K ℝ := Matrix.of fun j l => (Z' * UC'ᵀ) j (c l) / e l with hMdef
  have hS : ∀ i j, 0 ≤ S i j := fun i j => h0A _ _
  have hM : ∀ i j, 0 ≤ M i j := by
    intro i l
    simp only [hMdef, Matrix.of_apply]
    apply div_nonneg _ (hepos l).le
    rw [Matrix.mul_apply]
    exact Finset.sum_nonneg fun x _ => mul_nonneg (h0Z _ _) (by rw [Matrix.transpose_apply]; exact h0C _ _)
  have rhs : ∀ k l, (UA * diagonal d * UCᵀ) (a k) (c l) = if k = l then e k else 0 := by
    intro k l
    rw [Matrix.mul_apply]
    simp only [Matrix.mul_diagonal, Matrix.transpose_apply, hUA, hUC]
    by_cases hkl : k = l
    · subst hkl; simp [he, Finset.sum_ite_eq', mul_comm, mul_left_comm, mul_assoc]
    · rw [ite_eq_right_iff.mpr (fun h => absurd h hkl)]
      apply Finset.sum_eq_zero
      intro x _
      by_cases hx : x = k
      · subst hx; simp [Ne.symm hkl, hkl]
      · simp [hx]
  have hSM : S * M = 1 := by
    ext k l
    have key : (S * M) k l = (UA' * Z' * UC'ᵀ) (a k) (c l) / e l := by
      rw [Matrix.mul_assoc, Matrix.mul_apply, Matrix.mul_apply, Finset.sum_div]
      refine Finset.sum_congr rfl fun x _ => ?_
      simp only [hSdef, hMdef, Matrix.of_apply]
      ring
    rw [key, heq, rhs]
    by_cases hkl : k = l
    · subst hkl; simp [(hepos k).ne']
    · simp [hkl, Matrix.one_apply_ne hkl]
  exact row_at_most_one S M hS hM hSM k j j' hj hj'

end Main


/-! RL-554: the collective corollary (E15, last step). Truth: X1 = U_A Z1 U_Bᵀ with Z1 k k > 0 and a link Z1 k l > 0
(k ≠ l); X2 = U_A diag(d2) U_Cᵀ and X3 = U_B diag(d3) U_Dᵀ with positive diagonal cores; a pure entity for every
community in A, B, C, D. Then no exact non-negative alternative with a DIAGONAL core for X1 (and any non-negative cores
for X2, X3, all four factor matrices replaced) exists: the link cannot be absorbed exactly. -/

section Corollary
variable {m q p s K : Type*} [Fintype m] [Fintype q] [Fintype p] [Fintype s] [Fintype K] [DecidableEq K]

omit [Fintype m] [Fintype q] in
lemma anchor_cell (U : Matrix m K ℝ) (V : Matrix q K ℝ) (Z : Matrix K K ℝ) (a : K → m) (b : K → q)
    (cU cV : K → ℝ) (hU : ∀ k j, U (a k) j = if j = k then cU k else 0)
    (hV : ∀ k j, V (b k) j = if j = k then cV k else 0) (k l : K) :
    (U * Z * Vᵀ) (a k) (b l) = cU k * Z k l * cV l := by
  simp only [Matrix.mul_apply, Matrix.transpose_apply, hU, hV, ite_mul, zero_mul, mul_ite, mul_zero,
    Finset.sum_ite_eq', Finset.mem_univ, ite_true]

omit [Fintype m] [DecidableEq K] in
lemma single_support_row {n' : Type*} (U : Matrix m K ℝ) (W : Matrix K n' ℝ) (r : m) (j : K)
    (h : ∀ x, x ≠ j → U r x = 0) (col : n') : (U * W) r col = U r j * W j col := by
  rw [Matrix.mul_apply, Finset.sum_eq_single j]
  · intro x _ hx; rw [h x hx, zero_mul]
  · intro hj; exact absurd (Finset.mem_univ j) hj

theorem no_exact_absorption
    (UA : Matrix m K ℝ) (UB : Matrix q K ℝ) (UC : Matrix p K ℝ) (UD : Matrix s K ℝ)
    (Z1 : Matrix K K ℝ) (d2 d3 : K → ℝ) (hd2 : ∀ k, 0 < d2 k) (hd3 : ∀ k, 0 < d3 k)
    (a : K → m) (b : K → q) (c : K → p) (dd : K → s) (cA cB cC cD : K → ℝ)
    (hcA : ∀ k, 0 < cA k) (hcB : ∀ k, 0 < cB k) (hcC : ∀ k, 0 < cC k) (hcD : ∀ k, 0 < cD k)
    (hUA : ∀ k j, UA (a k) j = if j = k then cA k else 0)
    (hUB : ∀ k j, UB (b k) j = if j = k then cB k else 0)
    (hUC : ∀ k j, UC (c k) j = if j = k then cC k else 0)
    (hUD : ∀ k j, UD (dd k) j = if j = k then cD k else 0)
    (k l : K) (hkl : k ≠ l) (hZkk : 0 < Z1 k k) (hZkl : 0 < Z1 k l)
    (UA' : Matrix m K ℝ) (UB' : Matrix q K ℝ) (UC' : Matrix p K ℝ) (UD' : Matrix s K ℝ)
    (g : K → ℝ) (Z2' Z3' : Matrix K K ℝ)
    (h0A : ∀ i j, 0 ≤ UA' i j) (h0B : ∀ i j, 0 ≤ UB' i j) (h0C : ∀ i j, 0 ≤ UC' i j)
    (h0D : ∀ i j, 0 ≤ UD' i j) (h0Z2 : ∀ i j, 0 ≤ Z2' i j) (h0Z3 : ∀ i j, 0 ≤ Z3' i j)
    (h1 : UA' * diagonal g * UB'ᵀ = UA * Z1 * UBᵀ)
    (h2 : UA' * Z2' * UC'ᵀ = UA * diagonal d2 * UCᵀ)
    (h3 : UB' * Z3' * UD'ᵀ = UB * diagonal d3 * UDᵀ) : False := by
  have pA := anchors_stay_pure UA UC d2 hd2 a c cA cC hcA hcC hUA hUC UA' Z2' UC' h0A h0Z2 h0C h2
  have pB := anchors_stay_pure UB UD d3 hd3 b dd cB cD hcB hcD hUB hUD UB' Z3' UD' h0B h0Z3 h0D h3
  -- the cell of X1 between the pure-k A-entity and the pure-k (resp. pure-l) B-entity is positive
  have cell : ∀ l', 0 < Z1 k l' → ∃ j, UA' (a k) j ≠ 0 ∧ UB' (b l') j ≠ 0 := by
    intro l' hpos
    have e := anchor_cell UA UB Z1 a b cA cB hUA hUB k l'
    rw [← h1, Matrix.mul_apply] at e
    simp only [Matrix.mul_diagonal, Matrix.transpose_apply] at e
    have hne : (∑ j, UA' (a k) j * g j * UB' (b l') j) ≠ 0 := by
      rw [e]; exact (mul_pos (mul_pos (hcA k) hpos) (hcB l')).ne'
    obtain ⟨j, _, hj⟩ := Finset.exists_ne_zero_of_sum_ne_zero hne
    obtain ⟨hj1, hj2⟩ := mul_ne_zero_iff.mp hj
    exact ⟨j, (mul_ne_zero_iff.mp hj1).1, hj2⟩
  obtain ⟨j, hAj, hBk⟩ := cell k hZkk
  obtain ⟨j', hAj', hBl⟩ := cell l hZkl
  have hjj : j = j' := pA k j j' hAj hAj'
  subst hjj
  -- both pure B-entities (k and l) load only on column j
  have sk : ∀ x, x ≠ j → UB' (b k) x = 0 := fun x hx => by
    by_contra h; exact hx (pB k j x hBk h).symm
  have sl : ∀ x, x ≠ j → UB' (b l) x = 0 := fun x hx => by
    by_contra h; exact hx (pB l j x hBl h).symm
  -- read X3 at (pure-k B, pure-l D) = 0 and at (pure-l B, pure-l D) > 0
  have f1 := anchor_cell UB UD (diagonal d3) b dd cB cD hUB hUD k l
  have f2 := anchor_cell UB UD (diagonal d3) b dd cB cD hUB hUD l l
  rw [← h3, Matrix.mul_assoc, single_support_row _ _ _ j sk, Matrix.diagonal_apply_ne _ hkl] at f1
  rw [← h3, Matrix.mul_assoc, single_support_row _ _ _ j sl, Matrix.diagonal_apply_eq] at f2
  have w0 : (Z3' * UD'ᵀ) j (dd l) = 0 := by
    rcases mul_eq_zero.mp (by rw [f1]; ring : UB' (b k) j * (Z3' * UD'ᵀ) j (dd l) = 0) with h | h
    · exact absurd h hBk
    · exact h
  rw [w0, mul_zero] at f2
  exact (mul_pos (mul_pos (hcB l) (hd3 l)) (hcD l)).ne' f2.symm

/-- Same-facet version: X1 = U_A Z1 U_Aᵀ, observed only off the diagonal (masked diagonal), with a link Z1 k l > 0 (k ≠ l);
facet A also enters X2 = U_A diag(d2) U_Cᵀ (positive diagonal core); pure entities in A and C. No exact non-negative
alternative with a diagonal core for X1 (equal on all off-diagonal cells) and any non-negative core for X2 exists. -/
theorem no_exact_absorption_same_facet
    (UA : Matrix m K ℝ) (UC : Matrix p K ℝ) (Z1 : Matrix K K ℝ) (d2 : K → ℝ) (hd2 : ∀ k, 0 < d2 k)
    (a : K → m) (c : K → p) (cA cC : K → ℝ) (hcA : ∀ k, 0 < cA k) (hcC : ∀ k, 0 < cC k)
    (hUA : ∀ k j, UA (a k) j = if j = k then cA k else 0)
    (hUC : ∀ k j, UC (c k) j = if j = k then cC k else 0)
    (k l : K) (hkl : k ≠ l) (hZkl : 0 < Z1 k l)
    (UA' : Matrix m K ℝ) (UC' : Matrix p K ℝ) (g : K → ℝ) (Z2' : Matrix K K ℝ)
    (h0A : ∀ i j, 0 ≤ UA' i j) (h0C : ∀ i j, 0 ≤ UC' i j) (h0Z2 : ∀ i j, 0 ≤ Z2' i j)
    (h1 : ∀ i i', i ≠ i' → (UA' * diagonal g * UA'ᵀ) i i' = (UA * Z1 * UAᵀ) i i')
    (h2 : UA' * Z2' * UC'ᵀ = UA * diagonal d2 * UCᵀ) : False := by
  have pA := anchors_stay_pure UA UC d2 hd2 a c cA cC hcA hcC hUA hUC UA' Z2' UC' h0A h0Z2 h0C h2
  have hne_ent : a k ≠ a l := by
    intro h
    have e1 : UA (a k) k = cA k := by rw [hUA]; simp
    have e2 : UA (a l) k = 0 := by rw [hUA]; simp [hkl]
    rw [h, e2] at e1; exact (hcA k).ne' e1.symm
  have e := anchor_cell UA UA Z1 a a cA cA hUA hUA k l
  rw [← h1 _ _ hne_ent, Matrix.mul_apply] at e
  simp only [Matrix.mul_diagonal, Matrix.transpose_apply] at e
  have hne : (∑ j, UA' (a k) j * g j * UA' (a l) j) ≠ 0 := by
    rw [e]; exact (mul_pos (mul_pos (hcA k) hZkl) (hcA l)).ne'
  obtain ⟨j, _, hj⟩ := Finset.exists_ne_zero_of_sum_ne_zero hne
  obtain ⟨hj1, hAl⟩ := mul_ne_zero_iff.mp hj
  have hAk := (mul_ne_zero_iff.mp hj1).1
  have sk : ∀ x, x ≠ j → UA' (a k) x = 0 := fun x hx => by
    by_contra h; exact hx (pA k j x hAk h).symm
  have sl : ∀ x, x ≠ j → UA' (a l) x = 0 := fun x hx => by
    by_contra h; exact hx (pA l j x hAl h).symm
  have f1 := anchor_cell UA UC (diagonal d2) a c cA cC hUA hUC k l
  have f2 := anchor_cell UA UC (diagonal d2) a c cA cC hUA hUC l l
  rw [← h2, Matrix.mul_assoc, single_support_row _ _ _ j sk, Matrix.diagonal_apply_ne _ hkl] at f1
  rw [← h2, Matrix.mul_assoc, single_support_row _ _ _ j sl, Matrix.diagonal_apply_eq] at f2
  have w0 : (Z2' * UC'ᵀ) j (c l) = 0 := by
    rcases mul_eq_zero.mp (by rw [f1]; ring : UA' (a k) j * (Z2' * UC'ᵀ) j (c l) = 0) with h | h
    · exact absurd h hAk
    · exact h
  rw [w0, mul_zero] at f2
  exact (mul_pos (mul_pos (hcA l) (hd2 l)) (hcC l)).ne' f2.symm

end Corollary


/-! RL-555: the reverse direction (mixed memberships turned into a community link). Truth: X = U_A diag(d) U_Cᵀ with
d > 0 (no link) and a pure entity for every community in A and C. Then in every exact non-negative alternative
U_A' Z' U_C'ᵀ, each row and each column of Z' has at most one non-zero cell: Z' is a diagonal matrix up to a relabelling
of communities, so no exact alternative carries a community link. -/

section Reverse
variable {m p K : Type*} [Fintype m] [Fintype p] [Fintype K] [DecidableEq K]

theorem no_exact_spurious_link (UA : Matrix m K ℝ) (UC : Matrix p K ℝ) (d : K → ℝ) (hd : ∀ k, 0 < d k)
    (a : K → m) (c : K → p) (cA cC : K → ℝ) (hcA : ∀ k, 0 < cA k) (hcC : ∀ k, 0 < cC k)
    (hUA : ∀ k j, UA (a k) j = if j = k then cA k else 0)
    (hUC : ∀ k j, UC (c k) j = if j = k then cC k else 0)
    (UA' : Matrix m K ℝ) (Z' : Matrix K K ℝ) (UC' : Matrix p K ℝ)
    (h0A : ∀ i j, 0 ≤ UA' i j) (h0Z : ∀ i j, 0 ≤ Z' i j) (h0C : ∀ i j, 0 ≤ UC' i j)
    (heq : UA' * Z' * UC'ᵀ = UA * diagonal d * UCᵀ) :
    (∀ x y y', Z' x y ≠ 0 → Z' x y' ≠ 0 → y = y') ∧ (∀ x x' y, Z' x y ≠ 0 → Z' x' y ≠ 0 → x = x') := by
  have pA := anchors_stay_pure UA UC d hd a c cA cC hcA hcC hUA hUC UA' Z' UC' h0A h0Z h0C heq
  have heqT : UC' * Z'ᵀ * UA'ᵀ = UC * diagonal d * UAᵀ := by
    have h := congrArg Matrix.transpose heq
    simpa [Matrix.transpose_mul, Matrix.mul_assoc] using h
  have pC := anchors_stay_pure UC UA d hd c a cC cA hcC hcA hUC hUA UC' Z'ᵀ UA' h0C
    (fun i j => h0Z j i) h0A heqT
  -- truth at the pure-entity cells
  have truth : ∀ k l, (UA' * Z' * UC'ᵀ) (a k) (c l) = cA k * diagonal d k l * cC l := by
    intro k l; rw [heq]; exact anchor_cell UA UC (diagonal d) a c cA cC hUA hUC k l
  have tpos : ∀ k, (UA' * Z' * UC'ᵀ) (a k) (c k) ≠ 0 := by
    intro k; rw [truth, Matrix.diagonal_apply_eq]; exact (mul_pos (mul_pos (hcA k) (hd k)) (hcC k)).ne'
  have tzero : ∀ k l, k ≠ l → (UA' * Z' * UC'ᵀ) (a k) (c l) = 0 := by
    intro k l hkl; rw [truth, Matrix.diagonal_apply_ne _ hkl]; ring
  -- each pure entity's new row has a non-zero cell
  have exA : ∀ k, ∃ j, UA' (a k) j ≠ 0 := by
    intro k; by_contra h; push_neg at h
    apply tpos k
    rw [Matrix.mul_apply]; apply Finset.sum_eq_zero; intro y _
    rw [Matrix.mul_apply]; simp [h]
  have exC : ∀ l, ∃ i, UC' (c l) i ≠ 0 := by
    intro l; by_contra h; push_neg at h
    apply tpos l
    rw [Matrix.mul_apply]; apply Finset.sum_eq_zero; intro y _
    simp [Matrix.transpose_apply, h]
  choose jA hjA using exA
  choose iC hiC using exC
  have sA : ∀ k x, x ≠ jA k → UA' (a k) x = 0 := fun k x hx => by
    by_contra h; exact hx (pA k (jA k) x (hjA k) h).symm
  have sC : ∀ l y, y ≠ iC l → UC' (c l) y = 0 := fun l y hy => by
    by_contra h; exact hy (pC l (iC l) y (hiC l) h).symm
  -- the alternative at the pure-entity cells is a single product
  have alt : ∀ k l, (UA' * Z' * UC'ᵀ) (a k) (c l) = UA' (a k) (jA k) * Z' (jA k) (iC l) * UC' (c l) (iC l) := by
    intro k l
    rw [Matrix.mul_apply, Finset.sum_eq_single (iC l)]
    · rw [single_support_row _ _ _ (jA k) (sA k), Matrix.transpose_apply]
    · intro y _ hy; rw [Matrix.transpose_apply, sC l y hy, mul_zero]
    · intro h; exact absurd (Finset.mem_univ _) h
  have zoff : ∀ k l, k ≠ l → Z' (jA k) (iC l) = 0 := by
    intro k l hkl
    have e := tzero k l hkl; rw [alt] at e
    rcases mul_eq_zero.mp e with h | h
    · rcases mul_eq_zero.mp h with h' | h'
      · exact absurd h' (hjA k)
      · exact h'
    · exact absurd h (hiC l)
  have zon : ∀ k, Z' (jA k) (iC k) ≠ 0 := by
    intro k h; apply tpos k; rw [alt, h]; ring
  have injA : Function.Injective jA := by
    intro k1 k2 h; by_contra hne
    exact zon k1 (by rw [h]; exact zoff k2 k1 (Ne.symm hne))
  have injC : Function.Injective iC := by
    intro l1 l2 h; by_contra hne
    exact zon l1 (by rw [h]; exact zoff l1 l2 hne)
  have surjA := Finite.surjective_of_injective injA
  have surjC := Finite.surjective_of_injective injC
  constructor
  · intro x y y' h1 h2
    obtain ⟨k, rfl⟩ := surjA x
    obtain ⟨l1, rfl⟩ := surjC y
    obtain ⟨l2, rfl⟩ := surjC y'
    have e1 : k = l1 := by by_contra hne; exact h1 (zoff k l1 hne)
    have e2 : k = l2 := by by_contra hne; exact h2 (zoff k l2 hne)
    rw [← e1, ← e2]
  · intro x x' y h1 h2
    obtain ⟨l, rfl⟩ := surjC y
    obtain ⟨k1, rfl⟩ := surjA x
    obtain ⟨k2, rfl⟩ := surjA x'
    have e1 : k1 = l := by by_contra hne; exact h1 (zoff k1 l hne)
    have e2 : k2 = l := by by_contra hne; exact h2 (zoff k2 l hne)
    rw [e1, e2]

end Reverse

#print axioms row_at_most_one
#print axioms anchors_stay_pure
#print axioms no_exact_absorption
#print axioms no_exact_absorption_same_facet
#print axioms no_exact_spurious_link
