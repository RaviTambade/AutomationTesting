import { Router } from "express";
import { products } from "../controllers/catalogController";
import { requireAuthentication } from "../middleware/requireAuthentication";

const router = Router();

router.get("/products", requireAuthentication, products);

export default router;
