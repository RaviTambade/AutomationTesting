export const paymentTestTokens = {
  success: "test-success",
  declined: "test-decline",
} as const;

export const isPaymentApproved = (token: string): boolean =>
  token === paymentTestTokens.success;
