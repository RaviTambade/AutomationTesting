import { Router } from "express";
import { checkout, processPayment } from "../controllers/checkoutController";
import { requireAuthentication } from "../middleware/requireAuthentication";

const router = Router();

router.get("/checkout", requireAuthentication, checkout);
router.post("/checkout/pay", requireAuthentication, processPayment);

export default router;
