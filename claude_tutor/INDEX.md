# Case study index

Card paths below are relative to claude_tutor/. "case_studies" alone means Fintech or Ecommerce: ask which.
Tutor rules: ask which folder; list its cases by number; when one is picked, fetch its card, give the 30-second summary, then explain end to end one part at a time in simple English, pausing for doubts. Creating new notes files is fine; ask before updating or deleting an existing file.
A card link is `https://raw.githubusercontent.com/DhyanendraSinghSikarwar/case_studies/main/claude_tutor/<card path>`.

## Folders
- Fintech (`case_studies/fintech`): 30 cases
- Ecommerce and quick commerce (`case_studies/ecommerce`): 23 cases
- Statistics (`stats_case_study`): 27 cases
- ML metrics (`ml_metrics_casestudy`): 14 cases
- Industry: finance (`ml_industry_case_studies/finance`): 24 cases
- Industry: quick commerce (`ml_industry_case_studies/qcommerce`): 24 cases
- Industry: edtech (`ml_industry_case_studies/edtech`): 12 cases

## Fintech (`case_studies/fintech`)
1. Choosing the right payment gateway for each payment — `case_studies/fintech/01_payment_routing_success_rate.md`
2. Scoring small businesses for loans — `case_studies/fintech/02_msme_credit_scoring.md`
3. Did the festive nudges really work — `case_studies/fintech/03_nudge_campaign_ab_test.md`
4. Finding where card payments fail — `case_studies/fintech/cs02_card_decline_funnel.md`
5. Testing one shared model for many payment decisions — `case_studies/fintech/cs03_foundation_model_evaluation.md`
6. Smarter alarms for payment health — `case_studies/fintech/cs04_adaptive_anomaly_alerts.md`
7. Can an AI agent review new merchants — `case_studies/fintech/cs05_merchant_review_automation.md`
8. Stopping UPI person to person fraud before money leaves — `case_studies/fintech/cs06_upi_p2p_fraud.md`
9. Screening online payments for fraud in real time — `case_studies/fintech/cs07_velocity_graph_fraud_screening.md`
10. Finding mule bank accounts — `case_studies/fintech/cs08_mule_account_detection.md`
11. One shared mule detector for many banks — `case_studies/fintech/cs09_mule_typology_alert_precision.md`
12. Catching fraud rings in buy now pay later — `case_studies/fintech/cs10_bnpl_fraud_rings_graph.md`
13. Which late borrowers should we phone first — `case_studies/fintech/cs12_collections_bucket_scorecards.md`
14. Can phone data replace a credit score — `case_studies/fintech/cs13_alternate_data_credit_scoring.md`
15. One credit model or many — `case_studies/fintech/cs14_segmented_underwriting.md`
16. How big a buy now pay later limit should each user get — `case_studies/fintech/cs15_bnpl_limit_assignment.md`
17. How much can a small shopkeeper borrow — `case_studies/fintech/cs16_merchant_qr_lending.md`
18. Are ten second loans as safe as branch loans — `case_studies/fintech/cs17_preapproved_pl_noninferiority.md`
19. Forty percent better than the bureau, but better at what — `case_studies/fintech/cs18_custom_score_vs_bureau.md`
20. Who should get a call, the likely payer or the persuadable one — `case_studies/fintech/cs19_collections_propensity_uplift.md`
21. Which product should the home screen show — `case_studies/fintech/cs20_propensity_ltv_ranking.md`
22. Choosing what to show on an app's home page — `case_studies/fintech/cs21_bayesian_trend_personalisation.md`
23. Working out what each bank payment was for — `case_studies/fintech/cs23_transaction_purpose_classification.md`
24. Can phone photos replace a car surveyor? — `case_studies/fintech/cs24_motor_inspection_cv_validation.md`
25. Testing an AI helper for health insurance claims — `case_studies/fintech/cs25_claims_copilot_evaluation.md`
26. Does chat really double insurance sales? — `case_studies/fintech/cs26_chat_conversion_causal.md`
27. Learning from phone calls and testing a new dialler — `case_studies/fintech/cs27_call_analytics_dialler.md`
28. How much does a slow call back cost? — `case_studies/fintech/cs28_speed_to_lead.md`
29. Did the warning really cut penny stock trading? — `case_studies/fintech/cs29_penny_stock_nudge_causal.md`
30. Is the support bot really solving problems? — `case_studies/fintech/cs30_support_automation_resolution.md`

## Ecommerce and quick commerce (`case_studies/ecommerce`)
1. Predicting delivery time and what to promise — `case_studies/ecommerce/cs01_delivery_eta_prediction.md`
2. Predicting kitchen time and sending the rider — `case_studies/ecommerce/cs02_prep_time_dispatch.md`
3. Stocking a quick-commerce dark store — `case_studies/ecommerce/cs03_dark_store_inventory.md`
4. Promising a delivery date without breaking it — `case_studies/ecommerce/cs05_delivery_promise_date.md`
5. Forecasting when the shelf runs empty — `case_studies/ecommerce/cs07_quickcommerce_demand_forecasting.md`
6. Do discounts really pay for themselves — `case_studies/ecommerce/cs08_price_elasticity_discounts.md`
7. Forecasting demand for a brand new fashion style — `case_studies/ecommerce/cs11_new_item_demand_forecasting.md`
8. Forecasts that add up, from warehouse to nation — `case_studies/ecommerce/cs12_hierarchical_probabilistic_forecasting.md`
9. Understanding Hinglish search queries — `case_studies/ecommerce/cs13_hinglish_search_queries.md`
10. Showing similar clothes for every item in a model photo — `case_studies/ecommerce/cs14_visual_similarity_recommendations.md`
11. Customers who bought this also bought — `case_studies/ecommerce/cs15_item_to_item_collaborative_filtering.md`
12. Finding the right dish even when it is spelled wrong — `case_studies/ecommerce/cs16_dish_search_ranking.md`
13. Ranking ads and normal products together — `case_studies/ecommerce/cs17_ads_ranking_ctr_cvr.md`
14. Showing new users and new widgets something useful — `case_studies/ecommerce/cs18_cold_start_exploration_bandits.md`
15. Trusting experiments, and when a normal A B test misleads — `case_studies/ecommerce/cs19_experimentation_ab_testing.md`
16. Predicting a new customer's future spend before the first order — `case_studies/ecommerce/cs20_customer_lifetime_value.md`
17. Does a paid membership really pay off — `case_studies/ecommerce/cs21_membership_programme_retention.md`
18. Who should get which discount within a budget — `case_studies/ecommerce/cs22_coupon_allocation_uplift_budget.md`
19. Spotting cash on delivery orders that will come back — `case_studies/ecommerce/cs25_cod_rto_prediction.md`
20. Telling a shopper to size up or down — `case_studies/ecommerce/cs26_size_fit_returns.md`
21. Catching fake and attacking ratings — `case_studies/ecommerce/cs27_fake_review_rating_fraud.md`
22. Support bots: tickets kept is not problems solved — `case_studies/ecommerce/cs29_support_automation_resolution.md`
23. Who gets the buy button, and is it fair — `case_studies/ecommerce/cs30_buy_box_seller_quality.md`

## Statistics (`stats_case_study`)
1. A health check of a personal loan book — `stats_case_study/01_loan_portfolio_health_check.md`
2. Do higher earners default less? — `stats_case_study/02_income_and_default.md`
3. Did the email campaign really increase loans? — `stats_case_study/03_email_campaign_conversion.md`
4. Designing and reading a one-tap checkout test — `stats_case_study/04_checkout_ab_test.md`
5. What correlation can and cannot tell us about card spending — `stats_case_study/05_correlation_card_spend.md`
6. Predicting a loan amount from income — `stats_case_study/06_loan_amount_simple_regression.md`
7. What really drives the loan amount customers ask for? — `stats_case_study/07_loan_amount_drivers.md`
8. Why did work experience seem to stop mattering? — `stats_case_study/08_work_experience_confounding.md`
9. When two income signals say the same thing — `stats_case_study/09_multicollinearity_credit_limit.md`
10. How much will a health insurance claim cost? — `stats_case_study/10_insurance_claim_cost.md`
11. Which savings customers are about to leave? — `stats_case_study/11_churn_logistic_regression.md`
12. Catching fraud when almost every payment is genuine — `stats_case_study/12_fraud_imbalanced_classification.md`
13. Is machine learning worth it for loan approval? — `stats_case_study/13_is_ml_worth_it.md`
14. Which channel brings the best credit card customers? — `stats_case_study/14_acquisition_channel_anova.md`
15. Are some branches slower, and does the new workflow help? — `stats_case_study/15_branch_processing_nonparametric.md`
16. Finding the unusual payments that really matter — `stats_case_study/16_payment_outliers.md`
17. What to do when income is missing from loan applications — `stats_case_study/17_missing_income.md`
18. A satisfaction survey: who did we really hear from? — `stats_case_study/18_survey_sampling_bias.md`
19. Testing one campaign across 40 customer groups — `stats_case_study/19_multiple_testing_segments.md`
20. Did the new loan approval policy make approvals harder? — `stats_case_study/20_simpsons_paradox_approvals.md`
21. Does cashback really reduce customer churn? — `stats_case_study/21_cashback_churn_causality.md`
22. Significant but useless, and not significant but promising — `stats_case_study/22_statistical_vs_practical_significance.md`
23. What a higher credit limit does to card spending — `stats_case_study/23_bootstrap_credit_limit_spend.md`
24. A fraud alert fired. How worried should we be? — `stats_case_study/24_bayes_fraud_alert.md`
25. Forecasting monthly digital payment volume — `stats_case_study/25_digital_payments_time_series.md`
26. Are overdue accounts being paid within 30 days? — `stats_case_study/26_collections_sla_time_to_event.md`
27. What really drives loan default — `stats_case_study/27_capstone_loan_default_drivers.md`

## ML metrics (`ml_metrics_casestudy`)
1. Classification metrics, the full course — `ml_metrics_casestudy/1_classification_metrics.md`
2. Regression metrics, the full course — `ml_metrics_casestudy/2_regression_metrics.md`
3. Choosing a classification metric, the guide — `ml_metrics_casestudy/classification_metrics_case_studies.md`
4. Part one: the four counts and the basic rates — `ml_metrics_casestudy/classification_part1_basic_and_cell_ratio.md`
5. Part two: combined scores and imbalanced data — `ml_metrics_casestudy/classification_part2_combined_and_imbalance.md`
6. Part three: judging probabilities and costs — `ml_metrics_casestudy/classification_part3_probability_and_calibration.md`
7. Part four: ranking scores and curves — `ml_metrics_casestudy/classification_part4_ranking_and_curves.md`
8. Part five: many classes, many labels and other scores — `ml_metrics_casestudy/classification_part5_multiclass_multilabel_and_other.md`
9. Choosing a regression metric, the guide — `ml_metrics_casestudy/regression_metrics_case_studies.md`
10. Part one: absolute and squared errors — `ml_metrics_casestudy/regression_part1_absolute_squared.md`
11. Part two: percentage and scaled errors — `ml_metrics_casestudy/regression_part2_percentage_scaled.md`
12. Part three: log errors, fit and agreement — `ml_metrics_casestudy/regression_part3_log_and_goodness_of_fit.md`
13. Part four: robust, lopsided and time series measures — `ml_metrics_casestudy/regression_part4_robust_asymmetric_timeseries.md`
14. Part five: forecast ranges and choosing models — `ml_metrics_casestudy/regression_part5_probabilistic_and_model_selection.md`

## Industry: finance (`ml_industry_case_studies/finance`)
1. Who will fail to repay a personal loan — `ml_industry_case_studies/finance/01_finance_credit_default_scoring.md`
2. Catching payment fraud in real time — `ml_industry_case_studies/finance/02_finance_fraud_detection.md`
3. Who should the collections team call first — `ml_industry_case_studies/finance/03_finance_collections_prioritization.md`
4. Which savings customers are quietly leaving — `ml_industry_case_studies/finance/04_finance_banking_churn.md`
5. Choosing each customer's credit card limit — `ml_industry_case_studies/finance/11_finance_credit_card_limit_assignment.md`
6. Spotting fake and stolen identities in loan applications — `ml_industry_case_studies/finance/12_finance_application_fraud_synthetic_identity.md`
7. Choosing the interest rate for each borrower — `ml_industry_case_studies/finance/13_finance_risk_based_loan_pricing.md`
8. Lending to small businesses using their cash flow — `ml_industry_case_studies/finance/14_finance_msme_cashflow_lending.md`
9. Early warning for loans that may get into trouble — `ml_industry_case_studies/finance/15_finance_portfolio_early_warning.md`
10. Finding suspicious health insurance claims — `ml_industry_case_studies/finance/16_finance_health_claim_fraud.md`
11. Pricing car insurance fairly for each risk — `ml_industry_case_studies/finance/17_finance_motor_insurance_pricing.md`
12. Reducing false alarms in money laundering monitoring — `ml_industry_case_studies/finance/18_finance_aml_alert_reduction.md`
13. Choosing the next product to offer a bank customer — `ml_industry_case_studies/finance/19_finance_cross_sell_clv.md`
14. How much cash to put in each ATM — `ml_industry_case_studies/finance/20_finance_atm_cash_forecasting.md`
15. Sorting bank transactions into categories — `ml_industry_case_studies/finance/21_finance_transaction_categorisation.md`
16. Understanding what a bank customer wants — `ml_industry_case_studies/finance/22_finance_support_intent_routing.md`
17. Which investors will stop their monthly investment — `ml_industry_case_studies/finance/23_finance_sip_stoppage_churn.md`
18. Which home loan customers will repay early — `ml_industry_case_studies/finance/24_finance_loan_prepayment.md`
19. Setting money aside for future loan losses — `ml_industry_case_studies/finance/25_finance_expected_credit_loss_stress_testing.md`
20. Checking identity on a video call — `ml_industry_case_studies/finance/26_finance_video_kyc_face_match.md`
21. Sending each payment down the best route — `ml_industry_case_studies/finance/27_finance_payment_routing_success_rate.md`
22. Checking whether a loan model is fair — `ml_industry_case_studies/finance/28_finance_credit_model_fairness_audit.md`
23. Which insurance customers will not renew — `ml_industry_case_studies/finance/29_finance_insurance_renewal_persistency.md`
24. Small first loans for people with no credit history — `ml_industry_case_studies/finance/30_finance_bnpl_micro_limit_underwriting.md`

## Industry: quick commerce (`ml_industry_case_studies/qcommerce`)
1. Forecasting demand for every product in every dark store — `ml_industry_case_studies/qcommerce/05_qcommerce_demand_forecasting.md`
2. Predicting delivery time, and what to promise the customer — `ml_industry_case_studies/qcommerce/06_qcommerce_eta_prediction.md`
3. How much discount to give, and on what — `ml_industry_case_studies/qcommerce/07_qcommerce_dynamic_discount_optimization.md`
4. Finding stock that the system shows but the shelf does not have — `ml_industry_case_studies/qcommerce/08_qcommerce_stockout_phantom_inventory.md`
5. Ranking search results so the right product comes first — `ml_industry_case_studies/qcommerce/31_qcommerce_search_ranking.md`
6. Suggesting add ons on the cart page — `ml_industry_case_studies/qcommerce/32_qcommerce_cart_addon_recommendation.md`
7. Planning how many delivery riders are needed — `ml_industry_case_studies/qcommerce/33_qcommerce_rider_demand_shift_planning.md`
8. Deciding which rider takes which order — `ml_industry_case_studies/qcommerce/34_qcommerce_order_batching_rider_assignment.md`
9. Choosing where to open the next dark stores — `ml_industry_case_studies/qcommerce/35_qcommerce_dark_store_location_selection.md`
10. Deciding how much to send to each store — `ml_industry_case_studies/qcommerce/36_qcommerce_replenishment_reorder_optimisation.md`
11. Checking fruit and vegetable quality with phone photos — `ml_industry_case_studies/qcommerce/37_qcommerce_fresh_produce_quality_grading.md`
12. Winning back customers who are going quiet — `ml_industry_case_studies/qcommerce/38_qcommerce_customer_reactivation.md`
13. Predicting which new customers will be valuable — `ml_industry_case_studies/qcommerce/39_qcommerce_new_user_conversion_early_ltv.md`
14. Stopping coupon abuse and false refund claims — `ml_industry_case_studies/qcommerce/40_qcommerce_promo_abuse_refund_fraud.md`
15. Choosing a replacement when an item is missing — `ml_industry_case_studies/qcommerce/41_qcommerce_item_substitution.md`
16. Setting delivery, handling and small cart fees — `ml_industry_case_studies/qcommerce/42_qcommerce_delivery_fee_optimisation.md`
17. Making picking faster inside the store — `ml_industry_case_studies/qcommerce/43_qcommerce_picker_productivity_pick_path.md`
18. Cleaning the product catalogue — `ml_industry_case_studies/qcommerce/44_qcommerce_catalogue_matching_attribute_extraction.md`
19. Predicting when suppliers deliver and how much — `ml_industry_case_studies/qcommerce/45_qcommerce_supplier_lead_time_fill_rate.md`
20. Sorting support complaints and refunding the clear ones — `ml_industry_case_studies/qcommerce/46_qcommerce_support_ticket_triage.md`
21. Sending fewer and better phone notifications — `ml_industry_case_studies/qcommerce/47_qcommerce_push_notification_optimisation.md`
22. Spotting riders who may stop working, to help them — `ml_industry_case_studies/qcommerce/48_qcommerce_rider_attrition.md`
23. Catching fake deliveries and fake locations fairly — `ml_industry_case_studies/qcommerce/49_qcommerce_rider_gps_spoofing.md`
24. Predicting the next half hour and calling extra help in time — `ml_industry_case_studies/qcommerce/50_qcommerce_intraday_nowcasting_surge_staffing.md`

## Industry: edtech (`ml_industry_case_studies/edtech`)
1. Spotting learners who are about to drop out of a course — `ml_industry_case_studies/edtech/09_edtech_dropout_prediction.md`
2. Deciding which sales leads to call first — `ml_industry_case_studies/edtech/10_edtech_lead_scoring.md`
3. Recommending what a student should study next — `ml_industry_case_studies/edtech/51_edtech_next_best_content_recommendation.md`
4. Grading written answers automatically, with teachers as backup — `ml_industry_case_studies/edtech/52_edtech_subjective_answer_grading.md`
5. A shorter test that adapts to each student — `ml_industry_case_studies/edtech/53_edtech_knowledge_tracing_adaptive_testing.md`
6. Offering a second course at the right moment — `ml_industry_case_studies/edtech/54_edtech_course_cross_sell_recommendation.md`
7. Predicting refunds and handling abuse fairly — `ml_industry_case_studies/edtech/55_edtech_refund_prediction_abuse.md`
8. Answering student doubts faster — `ml_industry_case_studies/edtech/56_edtech_doubt_routing_retrieval.md`
9. Scoring live class instructors fairly — `ml_industry_case_studies/edtech/57_edtech_live_class_engagement_instructor_quality.md`
10. Honest guidance on job placement chances — `ml_industry_case_studies/edtech/58_edtech_placement_outcome_prediction.md`
11. Spending the marketing budget where it really works — `ml_industry_case_studies/edtech/59_edtech_marketing_budget_allocation_cac_ltv.md`
12. Online exam monitoring that does not punish the honest — `ml_industry_case_studies/edtech/60_edtech_exam_proctoring_cheating_detection.md`
