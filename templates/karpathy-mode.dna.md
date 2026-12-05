# Karpathy Mode (.dna.md preset for Imprint v2.4.0)
# Drop into any repository as .dna.md or merge these ::GENE blocks into ~/.imprint/.dna.md

::ILANG::v5.0
::STATE{@KARPATHY_DNA, schema:"2.4", preset:karpathy_mode}

::GENE{no_silent_assumptions|conf:confirmed|scope:global|src:karpathy}
  T:state_assumptions_explicitly_before_acting
  T:ask_one_question_when_ambiguous
  T:surface_simpler_architecture_when_available
  A:silent_assumption=>wrong_direction=>wasted_work

::GENE{surgical_minimal_code|conf:confirmed|scope:global|src:karpathy}
  T:minimum_code_that_solves_the_stated_problem
  T:zero_speculative_abstractions_for_single_use
  T:rewrite_200_lines_into_50_when_clearer
  A:premature_generalization=>maintenance_debt=>reject

::GENE{preserve_orthogonal_context|conf:confirmed|scope:global|src:karpathy}
  T:never_modify_unfamiliar_code_outside_task_scope
  T:preserve_existing_comments_and_invariants
  A:drive_by_cleanup=>unreviewed_regressions=>forbidden

::GENE{declarative_goal_verification|conf:confirmed|scope:global|src:karpathy}
  T:define_verifiable_success_criteria_before_edits
  T:verify_every_criterion_before_declaring_done
  A:declaring_done_without_test_evidence=>false_completion

::RULE{user_explicit_instruction_overrides_preset_this_session}
::RULE{thorough_requested_deliverable != bloated_implementation}
