import { Router } from "express";
import { orderConfirmation, orderHistory } from "../controllers/orderController";
import { requireAuthentication } from "../middleware/requireAuthentication";

const router = Router();

router.get("/orders", requireAuthentication, orderHistory);
router.get("/orders/confirmation/:orderId", requireAuthentication, orderConfirmation);

export default router;
