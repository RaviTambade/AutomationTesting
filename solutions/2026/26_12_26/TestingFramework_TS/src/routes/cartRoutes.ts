import { Router } from "express";
import { addProduct, removeProduct, shoppingCart } from "../controllers/cartController";
import { requireAuthentication } from "../middleware/requireAuthentication";

const router = Router();

router.get("/cart", requireAuthentication, shoppingCart);
router.post("/cart/add/:productId", requireAuthentication, addProduct);
router.post("/cart/remove/:productId", requireAuthentication, removeProduct);

export default router;
