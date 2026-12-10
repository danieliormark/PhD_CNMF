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

#print axioms row_at_most_one
#print axioms rows_distinct_columns
#print axioms anchors_stay_pure
